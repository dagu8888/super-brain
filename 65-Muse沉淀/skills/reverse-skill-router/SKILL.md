# Reverse Skill Router — AI 逆向调度技能（青木 skills 4.0 拆解·完善版）

Source (collected 2026-11-09 at 古大's request, learning-inbox item 4): Douyin video by 青木教Python (@青木教Python）, “给大家分享这个最新的AI逆向skills 4.0！”, published 2026-11-05, video id 7704632230836129657, original short link https://v.douyin.com/a3IzcuLGT1g/ — hashtags #js逆向 #skill #ai逆向 #python爬虫.

**Provenance — read this first.** The pack in the video is the author's **own self-iterated, non-public skill pack** (his comment-reply: “没有来源我自己迭代的”; distribution was via his homepage/group, not a repo). The video gives **no GitHub link, no download, no install command, and never lists its 4 MCPs by name**. Everything in the “Video architecture” section below was reconstructed from the video's frames/subtitles/architecture diagram only; the audio was not transcribable in our read and the final ~1 minute was partly obscured, so that section is a faithful reconstruction, not a transcript and not the pack itself. This skill is an independently written router + methodology distilled from that architecture, cross-checked against two *public analogues* (not the video's source): `WhiteNightShadow/hello_js_reverse_skill` (JS-only, v3.10.0, method: problem routing + controlled experiments + evidence closure) and `zhaoxuya520/reverse-skill` (general router pack, routing by target type). Do not claim either public repo is 青木's 4.0.

## Video architecture (as shown, 2026-11-05)

Claimed shape: **8 Skills · 4 MCP · 7 stage gates** — “从批量出发，经运行时与协议两条路，落到可回放的采集”. Inputs: URL / JS file / 小程序 / Native program / firmware. The user no longer picks a skill: they give a prompt + target, the orchestrator routes, and a failed specialist **falls back to the orchestrator** to be re-routed.

| # | Specialist (as labelled in the video) | Covers |
|---|----------------------------------------|--------|
| 01 | **Trace 调度中枢 (Orchestrator)** | Routing / evidence gate / fallback — the single entry point |
| 02 | **REA 任意目标逆向** | Native · Electron · firmware — any-target RE, paired with an RE MCP |
| 03 | **Akamai 协议复现 (Protocol)** | sensor_data · _abck protocol reproduction |
| 04 | **iv8 Web 逆向 (Runtime Patch)** | Python + V8 runtime env-patching · Reese84 |
| 05 | **验证码协议 (Captcha Protocol)** | GT3 / GT4 · 易盾 · TDC — protocol side of captchas |
| 06 | **验证码视觉 (Captcha Vision)** | YOLO · ONNX · CLIP — visual/slider side, local models |
| 07 | **微信小程序 (WMPF)** | WMPF · AppService — mini-program targets (author notes these update often) |
| 08 | **NV8 Node 补环境 (Node Runtime)** | Node-side env-patching runtime |

Underneath the specialists, the diagram shows two execution roads plus an output layer:
- **Runtime road:** iv8 Python env-patch (lifecycle · XHR/fetch · curl_cffi), NV8 Node runtime, local-GPU vision inference (ONNX, batch export).
- **Protocol/algo road:** pure algorithm restoration (签名 · 加解密 · 参数构造） and per-vendor protocol reproduction.
- **Output:** a resident Node collection pipeline — the end state is *replayable collection*, not a one-off answer.

An earlier screenshot in the video lists the pre-4.0 individual skills this orchestrator absorbed: env-patch, find-crypto-entry, ast-deobfuscate, web-protocol-recovery, gt4-protocol-reverse, tencent-slide-tdc-env, iv8-web-reverse, browser-hook-snippets, rs-reverse, waf-cookie-pure-first, skill-creator. That list is the best public clue to the pack's actual working parts: locate the crypto entry, AST-deobfuscate, hook in the browser, then choose env-patch or protocol recovery.

## The idea worth keeping

One orchestrator, many narrow specialists, evidence gates between stages, and a fallback loop. A specialist that cannot close its stage does not improvise — it returns to the orchestrator with its evidence, and the orchestrator re-routes (different specialist, different road, or stop). This is the same lesson as Super-Brain's 中台： routing and acceptance are one job; execution is another.

## Our improved workflow (this is the callable part)

### Gate 0 — Scope before anything (hard gate)
State, in writing, before touching a target: what the target is, who owns it / what authorisation covers it (own system, a written pentest/CTF scope, own-account data collection the platform permits, a local sample), and what “done” means. **No authorisation → no active work on the target**; offline analysis of a sample the user lawfully has is the fallback. Vendor anti-bot/captcha tracks (#03/#05/#06) are for authorised testing and research contexts — this skill routes and structures that work, it does not supply ready-made bypasses for third-party protections, and it stops at this gate when the purpose is scraping or access a platform has not permitted.

### Routing — pick the track by target + symptom
| Target / symptom | Track | First move |
|---|---|---|
| Web JS: unknown sign/token param | JS reverse (find-crypto-entry) | Capture one clean request baseline; find who writes the param before reading any code |
| Obfuscated JS (string arrays, control-flow flattening, JSVMP) | AST deobfuscate → then JS reverse | Classify the obfuscation first; JSVMP goes to interpreter-tracing, not AST rewriting |
| Works in browser, fails locally | Runtime road (iv8 / NV8 env-patch) | Diff browser vs local environment reads; patch only the reads that are actually taken |
| Stable protocol, want no browser at runtime | Protocol/algo road | Isolate the value's source, binding and freshness; re-implement purely and verify offline |
| Vendor token family (Akamai/Reese84/瑞数-type) | Protocol track | Treat as a versioned protocol, not a “signature”: record version identity, expect expiry |
| Captcha in scope (authorised) | Protocol track first, Vision track for the visual half | Split the problem: protocol construction vs image/slider solving are separate deliverables |
| WeChat mini-program | WMPF track | Expect frequent target updates; version-pin every finding to the build you actually analysed |
| Native / Electron / firmware | REA track | Triage file type → quick strings/imports sweep → decompile or dynamic hook, in that order |
| Nothing matches | Back to orchestrator | Say so and propose a new track; never force-fit a target into the wrong specialist |

### Seven stage gates (our version — pass each with evidence, or fall back)
1. **Triage** — target identified, baseline captured (one known-good request / run), case folder opened.
2. **Locate** — the entry point that produces the value/behaviour is found, with the call chain as evidence, not a guess.
3. **Observe** — runtime behaviour sampled under a *controlled experiment*: one variable changed at a time, control group kept, result classified.
4. **Route decision** — runtime road vs protocol/algo road chosen explicitly, with the reason written down (see decision table).
5. **Reproduce** — an independent local reproduction exists (pure algo, patched runtime, or protocol client) that runs without the original page/app open.
6. **Verify** — reproduction compared against fresh real samples: byte-for-byte where the value is deterministic; dynamic fields (timestamp, nonce, IV, random) identified and excluded by name, not hand-waved. An independent implementation/checker beats re-running the same code.
7. **Deliver as a pipeline** — replayable collection/analysis pipeline + a regression fixture (saved samples + expected outputs), so a target update shows up as a failed check, not a silent wrong answer.

### Runtime road vs protocol/algo road
| | Runtime (env-patch) | Protocol / pure algo |
|---|---|---|
| Gets working | Faster | Slower |
| Runtime cost | Needs a JS engine (V8/Node) in the loop | None — plain Node/Python |
| Breaks when | Environment detection changes | Algorithm/protocol version changes |
| Prefer when | The value depends on a large, living SDK/runtime | The algorithm is isolated and stable, or the pipeline must run headless at scale |

### Evidence and case discipline (the improvement over the video version)
- One case folder per target: baseline samples, experiment ledger (what was changed, what happened), version identity (hashes of the JS/SDK/sample analysed), findings.
- Every conclusion carries its scope: which version, which account/session state, which date. A result without a version is an anecdote.
- Site/vendor-specific facts live in the case folder only — never promoted into this router. Only *method* graduates into the skill (this is how the skill self-evolves without rotting).
- Fallback is a first-class outcome: gate failed → return to the orchestrator with the evidence and the reason; re-route, downgrade the claim, or stop. No silent retries with random changes.

## Honest assessment of the video pack (for 古大's judgement)
- **Strong:** the orchestrator + evidence-gate + fallback shape; absorbing a pile of single-purpose skills into routed specialists; ending at a resident, replayable pipeline instead of a demo.
- **Unverified:** the on-screen claims （极验/瑞数/滑块/主流大厂加密 “都能搞定”) are marketing lines in a demo video — no code, no repo, no end-to-end evidence was published with it, and the author sells access via his group. Treat capability claims as unproven until tested on a real, authorised target.
- **Fragile by design:** vendor-protocol specialists (Akamai, Reese84, GT/TDC, mini-programs) expire with the vendor's next update; without version tracking and regression fixtures (added above), such a pack silently degrades.
- **Missing in the video:** any visible scope/authorisation gate, tool-inventory fallback, or case/regression discipline — all added in this version.

## Risks and limits
- **Authorisation and platform terms:** active reverse work against systems the user does not own or have permission to test is out of scope for this skill, full stop. Captcha/anti-bot circumvention for unpermitted scraping is the highest-risk track — Gate 0 decides, and “the video said it can” is not authorisation.
- **No upstream to install:** there is nothing to download from the video. Do not install look-alike repos claiming to be “4.0”, and do not run bootstrap/install scripts from any reverse-skill pack without reading them first and 古大's explicit approval — at least one public analogue's core file was flagged in our own intake for embedding agent-execution directives.
- **Tools are per-machine:** this router assumes nothing about which of IDA/Ghidra/Frida/jadx/a browser-MCP are actually present. Check the local tool inventory at Gate 1 and degrade gracefully (static before dynamic, free tools before licensed ones); never invent a tool result.
- **Claims discipline:** “routed”, “located” and “reproduced” are different claims. Only Gate 6 evidence supports “verified”.

## How to use this skill
- 古大 hands over a URL / JS file / mini-program / binary / firmware sample and says 逆向/看一下这个签名/这个参数怎么来的 → run Gate 0, route with the table, work the gates, deliver at Gate 7 standard.
- 古大 asks what the 青木 4.0 pack is / whether it's worth getting → answer from Provenance + Honest assessment: private pack, architecture known, code and claims unverified, access via the author's group is his call.
- A finished case teaches a reusable method (not a site fact) → append it to the routing table or gates with its date; site facts stay in the case folder.
