#!/usr/bin/env python3
"""No-login Douyin video extractor.

Usage:
    extract.py <douyin short link | video URL | aweme_id> [--json] [--no-transcribe]

Prints title/author/stats/description and the spoken copy (ASR transcript).
Uses a guest (visitor) identity minted by a headless browser - no account,
no login, no QR scan, no user cookies. Identity is cached in identity.json
and re-minted automatically when the platform rejects it.
"""
import argparse
import asyncio
import json
import os
import re
import socket
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "repo" / "src"))
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(ROOT / "browsers"))

import httpx  # noqa: E402
from dtk.core.logging import configure as _configure_dtk_logging  # noqa: E402
_configure_dtk_logging(level="warning")
from dtk.core.types import Platform  # noqa: E402
from dtk.platforms.douyin.adapter import DouyinAdapter  # noqa: E402
from dtk.signing.base import RequestSpec, SigningSession, StaticFingerprint  # noqa: E402
from dtk.signing.native.signer import NativeSigner  # noqa: E402

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36")
IDENTITY_FILE = ROOT / "identity.json"
IDENTITY_TTL = 6 * 3600
CHAIN_PROXY_PORT = 18080


def log(*a):
    print(*a, file=sys.stderr)


def proxy_env():
    return os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")


def http_client():
    return httpx.AsyncClient(timeout=60, follow_redirects=True,
                             proxy=proxy_env(), trust_env=False,
                             verify=os.environ.get("SSL_CERT_FILE") or True)


def ensure_chain_proxy():
    """Chromium cannot use the sandbox egress proxy directly; relay via localhost."""
    with socket.socket() as s:
        s.settimeout(1)
        if s.connect_ex(("127.0.0.1", CHAIN_PROXY_PORT)) == 0:
            return
    log("[extract] starting chain proxy")
    subprocess.Popen([sys.executable, str(ROOT / "chain_proxy.py")],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True)
    for _ in range(30):
        with socket.socket() as s:
            s.settimeout(1)
            if s.connect_ex(("127.0.0.1", CHAIN_PROXY_PORT)) == 0:
                return
        time.sleep(0.3)
    raise RuntimeError("chain proxy did not start")


async def mint_identity():
    from playwright.async_api import async_playwright
    ensure_chain_proxy()
    log("[extract] minting guest identity (headless browser, no login)")
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True, proxy={"server": f"http://127.0.0.1:{CHAIN_PROXY_PORT}"},
            args=["--no-sandbox"])
        ctx = await browser.new_context(
            user_agent=UA, locale="zh-CN", timezone_id="Asia/Shanghai",
            viewport={"width": 1920, "height": 1080}, ignore_https_errors=True)
        page = await ctx.new_page()
        await page.goto("https://www.douyin.com/", wait_until="domcontentloaded",
                        timeout=60000)
        jar = {}
        for _ in range(25):
            await page.wait_for_timeout(1000)
            jar = {c["name"]: c["value"] for c in await ctx.cookies()
                   if "douyin.com" in c["domain"]}
            if "UIFID_TEMP" in jar and "ttwid" in jar:
                break
        await browser.close()
    if "UIFID_TEMP" not in jar:
        raise RuntimeError(f"mint failed, cookies got: {sorted(jar)}")
    IDENTITY_FILE.write_text(json.dumps(
        {"cookies": jar, "ua": UA, "minted_at": time.time()}))
    return jar


async def load_identity(force=False):
    if not force and IDENTITY_FILE.exists():
        data = json.loads(IDENTITY_FILE.read_text())
        if time.time() - data.get("minted_at", 0) < IDENTITY_TTL:
            return data["cookies"]
    return await mint_identity()


async def resolve_aweme_id(raw):
    raw = raw.strip()
    m = re.search(r"/(?:video|note)/(\d{10,})", raw)
    if m:
        return m.group(1)
    if re.fullmatch(r"\d{10,}", raw):
        return raw
    m = re.search(r"https?://\S+", raw)
    if not m:
        raise ValueError(f"no link or id found in: {raw!r}")
    url = m.group(0)
    async with http_client() as client:
        r = await client.get(url, headers={"User-Agent": UA})
        final = str(r.url)
    m = re.search(r"/(?:video|note)/(\d{10,})", final) or re.search(r"modal_id=(\d{10,})", final)
    if not m:
        raise ValueError(f"could not resolve aweme id from {url} -> {final}")
    return m.group(1)


async def fetch_detail(aweme_id, jar):
    adapter = DouyinAdapter()
    spec_d = adapter.build_request("douyin.content_detail", aweme_id=aweme_id)
    spec = RequestSpec(method=spec_d["method"], url=spec_d["url"],
                       params=spec_d["params"], headers=spec_d["headers"])
    signed = await NativeSigner(Platform.DOUYIN).sign(
        spec, StaticFingerprint(UA, "Win32", 1920, 1080),
        SigningSession(cookies=jar))
    headers = dict(spec_d["headers"])
    headers.update(signed.headers)
    headers["User-Agent"] = UA
    headers["Cookie"] = "; ".join(f"{k}={v}" for k, v in jar.items())
    async with http_client() as client:
        r = await client.get(spec_d["url"] + "?" + signed.query, headers=headers)
    if r.status_code != 200:
        raise RuntimeError(f"detail HTTP {r.status_code}: {r.text[:200]}")
    data = r.json()
    if data.get("status_code") != 0 or not data.get("aweme_detail"):
        raise RuntimeError(f"detail status_code={data.get('status_code')} "
                           f"{data.get('status_msg')}")
    return data["aweme_detail"]


async def download_media(aweme, dest):
    video = aweme.get("video") or {}
    urls = []
    for key in ("play_addr", "play_addr_h264", "download_addr"):
        urls += (video.get(key) or {}).get("url_list") or []
    if not urls:
        raise RuntimeError("no play url in detail payload")
    headers = {"User-Agent": UA, "Referer": "https://www.douyin.com/"}
    async with http_client() as client:
        for url in urls:
            try:
                async with client.stream("GET", url, headers=headers) as r:
                    if r.status_code != 200:
                        continue
                    with open(dest, "wb") as f:
                        async for chunk in r.aiter_bytes(1 << 16):
                            f.write(chunk)
                if dest.stat().st_size > 10000:
                    return dest
            except Exception as e:
                log(f"[extract] download try failed: {e}")
    raise RuntimeError("media download failed on all urls")


def transcribe(media_path):
    wav = media_path.with_suffix(".wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(media_path),
                    "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    from funasr_onnx import CT_Transformer, Fsmn_vad, Paraformer
    models = ROOT / "models"
    asr = Paraformer(str(models / "asr"), batch_size=1, quantize=True)
    vad = Fsmn_vad(str(models / "vad"), batch_size=1, quantize=True)
    punc = CT_Transformer(str(models / "punc"), quantize=True)
    segments = vad(str(wav))
    texts = []
    for seg in segments[0] if segments else []:
        start, end = seg[0] / 1000, seg[1] / 1000
        piece = media_path.with_suffix(".seg.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(start),
                        "-to", str(end), "-i", str(wav), str(piece)], check=True)
        out = asr(str(piece))
        if out and out[0].get("preds"):
            texts.append(out[0]["preds"][0])
    text = "".join(texts)
    if text:
        text = punc(text)[0]
    return text


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("link")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-transcribe", action="store_true")
    args = ap.parse_args()

    aweme_id = await resolve_aweme_id(args.link)
    jar = await load_identity()
    try:
        aweme = await fetch_detail(aweme_id, jar)
    except RuntimeError as e:
        log(f"[extract] cached identity rejected ({e}); re-minting")
        jar = await load_identity(force=True)
        aweme = await fetch_detail(aweme_id, jar)

    author = aweme.get("author") or {}
    stats = aweme.get("statistics") or {}
    result = {
        "aweme_id": aweme_id,
        "title": aweme.get("item_title") or aweme.get("desc"),
        "desc": aweme.get("desc"),
        "author": author.get("nickname"),
        "author_followers": author.get("follower_count"),
        "duration_s": round((aweme.get("duration") or 0) / 1000, 1),
        "create_time": datetime.fromtimestamp(
            aweme["create_time"], tz=timezone.utc).astimezone().isoformat()
            if aweme.get("create_time") else None,
        "stats": {k: stats.get(k) for k in
                  ("digg_count", "comment_count", "collect_count", "share_count")},
        "share_url": aweme.get("share_url"),
        "transcript": None,
    }
    if not args.no_transcribe:
        media = Path("/tmp") / f"douyin_{aweme_id}.mp4"
        await download_media(aweme, media)
        log(f"[extract] downloaded {media.stat().st_size} bytes, transcribing")
        result["transcript"] = transcribe(media)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"标题：{result['title']}")
        print(f"作者：{result['author']}（粉丝 {result['author_followers']}）")
        print(f"时长：{result['duration_s']}s  发布：{result['create_time']}")
        s = result["stats"]
        print(f"数据：赞 {s['digg_count']} / 评论 {s['comment_count']} / "
              f"收藏 {s['collect_count']} / 分享 {s['share_count']}")
        print(f"简介：{result['desc']}")
        if result["transcript"] is not None:
            print(f"口播文案（ASR 转写）：\n{result['transcript']}")


if __name__ == "__main__":
    asyncio.run(main())
