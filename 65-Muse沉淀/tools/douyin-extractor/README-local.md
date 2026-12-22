# Douyin 免登录提取器（本地裸机版）

装于 2026-12-21，用户明确批准；全程无账号、无登录、无扫码、无用户 cookie。

## 用法

```bash
~/workspace/douyin-extractor/extract.sh '<抖音短链|视频URL|aweme_id>'
~/workspace/douyin-extractor/extract.sh '<链接>' --json          # JSON 输出
~/workspace/douyin-extractor/extract.sh '<链接>' --no-transcribe # 只要标题/作者/数据，不要口播文案
```

输出：标题、作者（粉丝数）、时长、发布时间、赞/评/藏/转、简介、口播文案（ASR 转写）。
进度日志走 stderr，正文走 stdout，可直接管道取用。

耗时参考：身份缓存命中时详情约 3 秒；首次或身份过期需重新铸造（无头浏览器约 15 秒）；
转写约等于视频时长的 1–2 倍 CPU 时间（26 秒视频全程约 57 秒，含铸造）。

## 原理

上游仓库 Evil0ctal/Douyin_TikTok_Download_API v5.2.0（Apache-2.0）的完整部署是
Docker 全栈（Postgres+Redis+浏览器RPC+下载器+转写器），沙箱无 Docker，故只取其核心库裸机运行：

1. **访客身份铸造**：Playwright 无头 Chromium 以访客身份打开 douyin.com，
   收割平台下发的 guest cookie（ttwid、UIFID_TEMP、__ac_signature 等），缓存到
   `identity.json`（6 小时有效；被平台拒绝时自动重铸重试一次）。
   注：UIFID_TEMP 无法伪造（服务端校验，实测伪造返回 Argus Validate Error），
   必须由真实浏览器会话取得——这正是上游 browser-rpc 铸造服务做的事。
2. **详情接口**：用仓库的原生签名（a_bogus + x-secsdk-web-signature）签
   `/aweme/v1/web/aweme/detail/`，httpx 带访客 cookie 请求。
3. **口播文案**：详情接口不含字幕文本，故下载视频（play_addr）→ ffmpeg 抽 16k 音频
   → FunASR Paraformer-zh-large ONNX int8 + FSMN-VAD + CT-Transformer 标点
   （与上游转写器同款，模型 SHA-256 与仓库文档核验值一致）。

沙箱出口走带认证的代理，Chromium 直连不通，故有 `chain_proxy.py` 本地转发
（127.0.0.1:18080，extract.py 自动拉起，无需手动管理）。httpx 需用环境变量
`https_proxy` + `SSL_CERT_FILE`（代理 MITM CA），extract.py 已处理。

## 目录

- `extract.sh` / `extract.py` — 入口
- `chain_proxy.py` — 本地代理转发（自动拉起）
- `identity.json` — 缓存的访客 cookie（勿外传；过期自动重铸）
- `repo/` — 上游仓库浅克隆（核心库以 PYTHONPATH 引用，未装全栈依赖）
- `venv/` — httpx/structlog/pydantic/playwright/funasr-onnx/onnxruntime
- `browsers/` — Chromium headless shell（约 380MB，curl 断点续传手动解压）
- `models/` — FunASR ONNX 模型（502MB，ModelScope 官方源）

## 安全核查（2026-12-21）

- 出站域名仅抖音/TikTok/字节系 + ipinfo/ipify（代理出口探测）；
  Telegram/webhook 为运营者自配通知通道，未配置不触发；无遥测、无凭证收集。
- 身份为平台下发的访客 cookie，不涉及任何用户账号。

## 局限

- ASR 转写有同音字/断句误差（如「家世」听成「家室」），引用金句时需留意；
  纯画面字幕（未口播的文字）转写不到。
- 访客身份有风控预算：高频调用可能被限流/拒绝，届时自动重铸；请保持人速、低频。
- 平台签名算法若升级，需 `git -C repo pull` 更新上游核心库后复测。
- 图文笔记（note）只出标题/简介，无口播转写。
