---
name: hot_ai_repos_index
description: GitHub 热门 AI 项目索引（2026-11-16 @themianoo 周榜 Top10 + 2026-11-20 @Zucchini_xp 趋势榜增补五项）— VoiceStudio 本地配音、Cloudflare security-audit-skill 对抗式审计、Matt Pocock skills 与 grill-me 拷问对齐、Orca 多 Agent 工作台、T3 Code、Impeccable/Hallmark/taste-skill 三个治 AI 审美、Vercel agent-desktop 元素树操控、HeyGen HyperFrames；增补：OpenHuman 低成本 Agent 运行时、agentmemory 编程 Agent 持久记忆、CloakBrowser 隐身浏览器（高风险定级）、AiToEarn 内容变现平台。含每项与本体系的接口和四个可迁移模式（拷问对齐/对抗复核/元素树操控/反AI味检查）。仅索引，未安装任何一项；引用或采用其中项目、查某个热门 Agent 工具的做法时调用。
---

# GitHub 热门 AI 项目索引 · 2026-11 周榜专辑

> 来源：X 用户 @themianoo 2026-11-16《本周 GitHub 神级项目 Top10》单帖（学习收件箱条目 20）。帖子是榜单口径，星数表示热度不是质量判决。**核实状态（2026-11-17 Muse 抽查）**：第 2、3、8 项已多源核实（见各卡）；其余各项未逐个核实，仓库地址以帖子为准、部分被 X 截断，采用前必须先开仓库核对地址、许可证与维护状态，并按 `reverse_skill_router` 的 Gate 0 过一遍再装。

## 项目卡

**1. VoiceStudio** — `debpalash/VoiceStudio`（帖子预览卡确认）
本地 AI 配音工作室（自称开源版 ElevenLabs 平替）：录一段干净人声克隆音色、一句话描述设计新声音、视频翻译配音/听写/转写/有声书，号称 646 种语言，免费本地跑免注册。帖子口径未核实。**红线（作者本人也提醒）**：克隆他人声音必须先取得本人同意。接口：与 `moonshine_voice` 同域（本地语音），是「云端配音服务的本地平替」候选。

**2. security-audit-skill（Cloudflare）** — `cloudflare/security-audit-skill`
把编码 Agent 变成安全审计员的技能，源头是 Cloudflare 内部漏洞发现流水线的单仓种子版。六阶段：侦察（架构与攻击面）→ 覆盖账本驱动的猎洞（多子 Agent 分区）→ 候选验证（**全新的对抗验证者专门试图推翻每条发现**）→ 结构化输出（发现 = JSON 记录 + 零依赖脚本校验格式）→ 独立记录复核 → 中立报告（已确认/待验证/已排除三类）。铁律：**发现者永不确认自己的发现**。运行目标代码必须进无外网的操作系统级沙箱；审计很吃 token，单轮覆盖不全（官方口径：单轮约查出重复轮次的一半）。安装：`npx skills add` 一行。

**3. Matt Pocock Skills** — `mattpocock/skills`
TypeScript 名师自用的 Agent 技能全集（39 个上下），小而可组合、与模型无关，支持 Claude Code / Codex / Copilot / Gemini CLI / Cursor / Pi 等。结构有个巧思：**用户触发的薄壳技能**（如 /grill-me 只有 7 行，只负责转调）+ **模型触发的方法技能**（grilling 存真正的方法）。明星技能：grill-me（开工前拷问对齐）、/tdd（红→绿单测循环）、/to-spec、/to-tickets、/implement、/code-review、/handoff、/teach。安装：插件市场或 `npx skills add`。

**4. Orca** — `stablyai/orca`（帖子给出完整地址）
AI 编程工作台：Claude Code、Codex 等多个 Agent 并行开工，每个 Agent 一个隔离工作区互不干扰；大任务自动拆分、派工、回收结果。帖子口径未核实。接口：与 `lobehub_collab_coding` 同域（多 Agent 协作），隔离工作区 ≈ 一台目标只许一个司机规则的工具化。

**5. T3 Code** — `pingdotgg/t3code`（帖子截断显示 t3co…，采用前核对）
一个界面遥控本机各家编程 Agent（Claude Code/Codex/Cursor，用自己的订阅）；人在外面可用手机批准 Agent 的下一步。帖子口径未核实。接口：与用户「手机遥控、审批在手机上点」的既有工作方式同构。

**6. Impeccable** — `pbakaus/impeccable`（帖子截断，采用前核对）
治 AI 网页审美之一：识别典型 AI 味（Inter 字体、紫蓝渐变、卡片套卡片等），带 **62 条确定性检查规则、不用大模型**直接扫描；自然语言调味（bolder 更大胆 / quieter 更收敛）。帖子口径未核实。

**7. Hallmark** — `nutlope/hallmark`（帖子截断；作者来自 Together AI）
治 AI 审美之二：50 套成套设计主题（纸张/字体/配色/质感打包），按页面用途排版；做完开真浏览器逐项自检；已有页面可用一句 redesign 只换设计不动内容。帖子口径未核实。

**8. agent-desktop（Vercel Labs）** — `vercel-labs/agent-desktop`
让 Agent 操作桌面软件的 CLI + C 库：不读截图、不做像素匹配，而是读操作系统**无障碍树（accessibility tree）**，输出带稳定编号（ref）的元素 JSON，Agent 按编号点击/输入，**点完再读一遍确认结果**。工具自身不含模型，循环在 Agent 侧。支持 macOS 13+/Windows 10 1809+/Ubuntu 24.04+；`npm install -g agent-desktop`；并行 Agent 各有独立光标。隐私注意：快照与剪贴板可能含桌面私密内容，不得进公开日志。

**9. HyperFrames（HeyGen）** — `heygen-com/hyperframes`（帖子截断，采用前核对）
「写网页出视频」：面向 Agent 的 HTML→MP4 流水线，对 Claude Code 描述需求即可生成带动画与素材的视频并导出 MP4，另有免费桌面版。帖子口径未核实。

**10. taste-skill** — `Leonxlnx/taste-skill`（帖子截断显示 taste…，采用前核对）
治 AI 审美之三：给 AI 的设计品味技能，主打高水准官网版式（单屏单主题、真实照片、严格对齐），交付前在真浏览器里以桌面/平板/手机多宽度自检通过才交。帖子口径未核实。

## 四个可迁移模式（本索引真正的价值）

**模式一 · 开工前拷问对齐（grill-me / grilling）**
动手前，Agent 反过来逐轮拷问需求方：编号问题、**每题附推荐答案**、把决策树的每个分支都问清、不留默认假设；一场拷问可以持续几十分钟，之后才许动工。与 `khazix_toolkit` 的 leader 法互补：leader 是先调研再提问（≤5 问、法与情报分离），grilling 是穷尽式清分支。适用：给 Grok/DSH/Trae 派大活、立项、写任务书之前，先过一轮拷问，把返工消灭在开工前。

**模式二 · 对抗式独立复核（security-audit）**
发现与确认必须分家：确认者是全新 Agent，其任务是**推翻**而不是盖章；发现先落成结构化记录、过确定性格式校验（不靠模型自觉）；最终报告三分类（已确认/待验证/已排除）；猎洞按覆盖账本推进而非凭感觉。与本体系既有纪律同源：独立验收（执行者不自批）、明卷/暗卷、`agent_evaluation` 的工具执行真实性。可直接套用到代码审计、系统审计与 FDE 评测中台的安全维。

**模式三 · 元素树操控 + 动作后复读（agent-desktop）**
能读结构化界面树就绝不截图猜坐标：按稳定 ref 操作，操作后重新读取界面验证生效——这正是 `agent_harness_design`「结果三分法、未知先查真实状态」的界面版。与 ESP32 蓝牙 HID（物理层万能但无反馈）形成对照：有无障碍树的桌面/应用优先元素树，iOS 这类封闭端才走 HID。

**模式四 · 反 AI 味设计检查（Impeccable / Hallmark / taste-skill）**
三家共同点：把「AI 味」变成可执行的检查与资产——确定性规则扫描（不耗模型）、成套主题库（把品味预制成资产）、**交付前真浏览器多视口自检**、自然语言微调（bolder/quieter）。与 `diagram_design`（编辑风图表纪律）、`vibe_coding_visual_dictionary`（视觉词典）互补：词典管「怎么描述想要的效果」，这组管「怎么检查和消除不想要的效果」。适用：Space、网页工件、FDE 给老板看的界面交付前过一遍。

## 2026-11-20 增补 · 趋势榜五项（学习收件箱条目 31）

> 来源：X 用户 @Zucchini_xp 2026-11-20《GitHub 今日星标涨幅五强》帖（经 @manorgw 转推到收件箱）。帖子里的「单日涨星数」未核实，且五个仓库的现总星数都在 2.8 万–4.3 万——都是 2025-02 / 2026-02 建仓的老仓在趋势榜回潮，不是新项目。帖子的一句话介绍有两处明显写偏（第 1、5 项），以下五卡均为 **2026-11-20 Muse 逐仓开页一手核实**。

**增 1. OpenHuman** — `tinyhumansai/openhuman`（42,764★ / GPL-3.0 / 2026-02-18 建仓 / Rust+Tauri）
帖子说它是「私人 AI 超脑」，其实本体是一个**开源 Agent 运行时（harness）**：卖点是便宜与规模——号称 $10 VPS 跑 500+ Agent、RLM 令牌压缩（大工具结果先压缩再喂模型）、Jev 小模型工具检索、统一 Rust 总线、内置记忆、桌面 App，另有隐私模式与本地模型支持，所以「私人」只算沾边。性能数字（2.6 倍省 token、单任务成本最低）来自其**自家跑的 10 道 SWE-bench 题基准**，样本小、厂商自测，按营销口径看。现为早期 Beta。接口：与 Super-Brain V2.0 的执行/调度层同域，其「每任务 token 与成本计量」正是用户额度痛点的对症模式；**GPL-3.0 有传染性**，拿它做产品底座前先想清许可证。

**增 2. agentmemory** — `rohitg00/agentmemory`（30,484★ / Apache-2.0 / 2026-02-25 建仓 / 55 个发行版）
给编程 Agent 用的**持久记忆服务**：用钩子自动捕获会话、决策与修复，BM25 免 Key 召回 + 可选向量嵌入，四层记忆固化；一个记忆库经 MCP 供 Claude Code / Codex / Cursor / **Pi / DeepSeek Harness** / OpenHuman 等共用。其 LongMemEval-S 数字是自家组件级测试且在 README 里老实标注了口径边界（组件检索 ≠ 全系统排名），可信度姿态比同类好。接口：与 `agent_memory_kb_architecture` 互补——用户的知识库是文档侧（Obsidian/Git），这是**会话侧**的捕获与召回层，正对 DSH/Pi 在他机器上「重启失忆、接力靠手抄」的毛病。候选，未安装。

**增 3. CloakBrowser** — `CloakHQ/CloakBrowser`（32,988★ / 包装层 MIT、二进制另有许可证且需 Key / 2026-02-22 建仓）
隐身 Chromium：87 处 C++ **源码级**指纹补丁（非 JS 注入），Playwright/Puppeteer 一行替换，humanize 拟人行为模式；免费版邮箱注册 Key（1 并发），Pro 按并发收费；二进制约 200MB 由厂商服务器自动下载。帖子介绍属实。**风险定级：这是明确以绕过网站机器人检测为目的的工具**——拿它访问禁止自动化的站点有封号与条款风险，二进制来源也是一笔供应链信任账。与 `claude_account_env` 的关系是反面的：那边是保号，这边是高风险用法。仅索引；任何真实使用须用户逐案点头，且不用于他自己的保命账号。

**增 4. Matt Pocock Skills** — `mattpocock/skills`：即本索引第 3 卡（2026-11-17 已核实）。帖子称今日 +3k 星，未复核；无新信息。

**增 5. AiToEarn** — `yikart/AiToEarn`（28,471★ / MIT / 2025-02-24 建仓 / 2,662 提交，五项里最老最实）
帖子说它是「AI 赚钱项目集合」，其实是一个**在运营的产品**：一人公司（OPC）内容营销智能体平台，Create（创作）/ Publish（一键分发 14+ 平台：抖音·小红书·快手·B站·视频号·公众号 + TikTok/YouTube/X 等）/ Engage（自动点赞关注、AI 回复评论、挖高转化信号）/ Monetize（商家推广任务市场，按 CPS/CPE/CPM 结果结算）；带 MCP 服务与技能包（含 DSH 插件形态），可 Docker 自部署，也有托管网页版。三条注意事项：① Engage 是平台自动化互动，用真账号有风控/封号风险，适用与小红书自动化工具同一道闸——先小号试、须用户点头；② 「赚钱」靠它的任务市场供单，收益未经核实，不是收入证明；③ 仓库带 API 中转商赞助，属商业生态，知悉即可。接口：与用户的口播视频流水线、自媒体创作中心、数字产品分发同域，是一个**渠道候选**。

## 使用纪律

- 本技能只是索引：**没有安装、部署或调用其中任何项目**。
- 星数与「一个月涨幅」均为帖子/热度口径，引用时注明来源与日期，不当作质量或安全结论。
- 任何一项真要采用：先开仓库核对（地址、许可证、最近提交、issue 区），第三方技能先过 `reverse_skill_router` Gate 0 授权检查，再谈安装。
