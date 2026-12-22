---
name: half_snow_skills
description: @half_of_snow 推荐的 8 个 Muse 技能仓库合集（2026-12-02 帖子），逐个一手核实：星数、协议、能不能装、要不要 key、有没有坑。结论：值得装的 2 个——Concat（开源版剪映，装台式机）与女娲（蒸馏人的元方法，已蒸馏成本地技能 nuwa_distill_method）；4 个只记索引；1 个直接跳过（别人家 Muse 环境快照，碰不得）；第 8 个 last30days 已有技能，重复。
---

# @half_of_snow 的 8 个 Muse 技能 · 全集核实

来源：X 用户 @half_of_snow（half，认证个人号，约 6,784 粉丝）2026-12-02 帖子《给 Muse 装完这 8 个技能，它就不只是聊天了》（status 2127959536854311023）。用户 2026-12-03 发来「全集沉淀学习，好用的就装上」——学习收件箱条目 51。7 个新仓库逐个用 browser.open 读了 GitHub 仓库页与 README 全文；第 8 个已沉淀过，不重复。

## 总表

| # | 仓库 | stars | license | 类型 | 需 key/账号/付费 | 处置 |
|---|---|---|---|---|---|---|
| 1 | jasonbitsmith/muse-skills | 1,039 | 未说明（无 LICENSE） | 300 条中文提示词模板（单个 README，无代码） | 否 | 只记索引 |
| 2 | ScrapeCreators/social-media-research-skills | 8,608 | MIT | 13 个社媒调研工作流技能 | **是，ScrapeCreators API key（付费，价格未标）** | 只记索引 |
| 3 | jub0t/Concat | 24,114 | AGPL-3.0-or-later | 桌面视频编辑器 + MCP | 否（无账号、无订阅） | **装（台式机）** |
| 4 | D4Vinci/Scrapling | 107,649 | BSD-3-Clause | Python 抓取框架 + MCP + Skill | 否（库免费；代理另购） | 只记索引 |
| 5 | kgmkm/muse-grok-x-search | 556 | MIT | X 实时搜索微型技能 | **是，Grok Build + SuperGrok/X Premium 或 XAI_API_KEY** | 只记索引 |
| 6 | win4r/MuseAI-Skills | 838 | 无统一许可 | 别人家 Muse 环境的非官方快照（68 技能文档 + 约 2GB 二进制） | 否（但根本跑不起来） | **跳过** |
| 7 | alchaincyf/nuwa-skill | 39,582 | MIT | 蒸馏人的元技能（女娲） | 否 | **装（已蒸馏成本地技能）** |
| 8 | mvanhorn/last30days-skill | 71,988 | MIT | 近 30 天全网调研 | 否 | 已有（条目 37，技能 last30days），重复 |

## 逐个结论

### 1. muse-skills（国内生活技能包）——只记索引
- 300 条中文"跟 Muse 说三句话就能办一件事"的提示词模板，按 15 个分类（快递、保价、抢票、账单、健康等），本土生活服务占 54 条最大；每条 = 一句痛点 + 三步口令 + 一句"实话"（边界说明）；末尾 16 条"实话实说"是反向清单（Muse 做不到的事）。
- **无代码可装**：用法就是复制三步口令去对话。内容大多是 Muse 原生就有的能力，属于话术清单而非能力增量。
- ⚠️ 旗标：每条末尾都重复作者的 Muse 邀请码（300 次）+ 文末打赏二维码，是带邀请返利的引流内容；第 001 条教用户用 Cookie-Editor 导出京东 Cookie 粘贴给 Muse——**把登录 Cookie 交给 AI 是高风险操作，绝不照做**。

### 2. social-media-research-skills（社媒调研）——只记索引
- 13 个技能：爆款挖掘（outlier-post-finder）、评论挖矿（comment-mining，VOC 报告）、竞品拆解、广告库分析（Meta/Google/LinkedIn 在投广告）、视频转录分析、趋势发现、达人名单、受众研究、舆情简报、需求验证、账号拆解、内容再利用。
- 安装是 `npx skills add ScrapeCreators/social-media-research-skills`，但数据层走 ScrapeCreators 付费 API，**没 key 装了也跑不起来**，README 没标价格，先别买。
- 方法论值得偷：爆款挖掘、评论挖矿、竞品拆解的流程可蒸馏进 `opportunity_radar`；与 `xiaohongshu_monetization` 有交集（偏英文社媒方法论）；与 `last30days` 的趋势部分重合。合规姿态明确：只采公开数据，不承诺登录后/私密数据，输出附来源链接。

### 3. Concat（全自动剪辑）——装到台式机
- 免费开源跨平台视频编辑器（macOS/Windows/Linux/Android），本地运行、无水印、无账号、无订阅；多轨时间线、4K 60 导出、关键帧、变速曲线、100+ 特效/转场、25 个音效；本地 AI：自动字幕、声音分离、TTS + 声音克隆、背景移除/绿幕；27 种语言含中文。
- **Agent 可驱动**：内置 MCP 服务器（`concat --mcp`）与 JSON-RPC API，附带 `.claude/skills/run-concat` 技能——这是现有视频线缺的"编辑"侧，与 `moneyprinter_turbo`、`oral-video-pipeline`（生成侧）互补，与 `claude_video_watch`（验收侧）互补。
- 注意：明确标注 beta；Windows 安装包未签名（SmartScreen 拦截，点"更多信息 → 仍要运行"，只从官网/Releases 下）；声音克隆只克隆有授权的声音；**AGPL-3.0：自己用没问题，闭源再分发/商用需另购商业许可**。
- 安装说明在 `~/workspace/your_files/concat-desktop-install-brief-20261203.md`；装到他的台式机/笔记本，**不要装在沙箱**（无桌面、无 GPU 的桌面应用）。

### 4. Scrapling（抓数据神器）——只记索引
- Python 抓取框架：高速 HTTP + 隐身浏览器 + 强力解析 + 并发爬虫；Fetcher/StealthyFetcher（TLS 指纹模拟、HTTP/3、Cloudflare Turnstile 处理、代理轮换）、类 Scrapy 的 Spider、CSS/XPath/正则抽取、一行出干净 Markdown、MCP 服务器、CLI、官方 Agent Skill。
- 🔴 **核心卖点就是绕拦截**：README 明写"轻松绕过所有类型的 Cloudflare Turnstile"、"用隐身浏览器绕过遇到的任何 CAPTCHA"、TLS 指纹伪造——与他的纪律（人速、守 robots.txt、不搞规避）直接冲突；Disclaimer 虽写"仅供教育研究、遵守 ToS"，但功能设计与之相反。
- 与 `crawl4ai` 高度重合（Markdown 输出、CSS/XPath 抽取、深爬、浏览器控制、MCP），增量只有 Spider 框架更完整、CLI 更顺手、反爬更强。**不装**：别因为它星数高（107,649）就装。

### 5. muse-grok-x-search（X 实时搜索）——只记索引
- 给 Muse 加 X 搜索的微型技能：调 xAI 编程 agent Grok Build 的 CLI，用其内置 `x_search` 搜 X 公开帖子；只读设计（提示词明确禁止发帖/回复/点赞/转发/关注）；用例是查自己帖子的反响、收集早期反馈、追踪特定账号。
- **必须有 Grok Build 可用账号**：SuperGrok / X Premium 家族套餐，或 `XAI_API_KEY`——他目前没有已知的 Grok Build 订阅（他的 GrokBot 是另一个产品）。搜索消耗 Grok Build 订阅额度，Grok Build 还在 beta。
- 与现有 X 路线部分重合：他已有 FxTwitter 访客路线（`no_login_link_reading`，只能读已知链接）与 GrokBot（bus 直连）；这条的优势是在 Muse 里直接搜 X 全网实时帖。等他有了订阅再装，方法论值得记一条。

### 6. MuseAI-Skills（内置技能全集）——跳过，碰不得
- 🔴 **这是一份别人家 Muse 环境的快照**：68 个随包技能文档、连接器权限清单、Linux 运行环境脚本、核心二进制，原始文件约 2.02GB（Git LFS），72 个 SKILL.md 路径 = 68 个独立技能 + 4 个符号链接。README 自己坦白：非官方存档，部分配套程序缺失，"存档中可见 ≠ 官方来源已认证、可独立运行"，**当前快照无法独立启动**。
- **绝对不能"装上"**：路径结构与他自己的 live 环境逐字对应（`home/hatch/`、`opt/hatch/`），用陌生人的快照覆盖自己正在运行的 home 与系统目录等于灾难。随包脚本含绝对路径、挂载、权限与系统服务操作。
- ⚠️ 顶部"注册可得 10 亿 token"是未经证实的营销宣称；无统一再分发许可。
- 对他没有新增能力：68 个技能就是他每天在用的 Muse 自身技能（gmail、goals、artifacts、shopping、duffel 等全在列表里）。想研究技能写法直接读自己环境里的 live 技能。

### 7. 女娲 nuwa-skill——已装（蒸馏成本地技能）
- 元技能：输入一个名字，自动调研、提炼、验证，把任何人的思维方式做成可调用的视角技能。已蒸馏 14 人物 + 1 主题，各为独立仓库可单装（Paul Graham、张一鸣、Karpathy、Ilya、MrBeast、特朗普、乔布斯、马斯克、芒格、费曼、纳瓦尔、塔勒布、张雪峰、孙宇晨；主题 skill 为 X 导师）。
- 方法论见本地技能 **`nuwa_distill_method`**（按他的规矩用自己的话重写，不植入上游原文）：先验快照 → 六路采集与封存（封存件当考题，不进 Skill）→ 提炼（5–8 招式、3–7 心智模型三重验证、案例卡）→ 成形（SKILL.md ≤350 行 + 案例库 + 原话库）→ **独立 agent 双盲验证**（带 skill 与不带 skill 各答一遍，评审不知哪份是哪份，结果写进 FIDELITY.md）。
- DSH 插件形态现成（`dsh plugin --profile web add github:alchaincyf/nuwa-skill`），对上他的 DSH 一号/二号——但那是上游原文直装，他的机器上装之前由他定；本地蒸馏版已可用。
- 注意：人物 skill 是风格仿真不是真人，README 自己强调"不是角色扮演，是认知框架提取"；15 个官方 skill 自称全员 A 级（≥85 分）是作者自测数据，未经独立验证，别当事实引用。

## 装了什么、没装什么
- **已装**：女娲方法论 → 本地技能 `nuwa_distill_method`（可检索、可调用）；Concat → 台式机安装说明已写好（`~/workspace/your_files/concat-desktop-install-brief-20261203.md`），等他一句话就由 DSH 一号在台式机上装，或他自己从 concatapp.com 下。
- **只记索引**：muse-skills、社媒调研、Scrapling、Grok X 搜索（见上）。
- **跳过**：MuseAI-Skills（别人家环境快照）。
- **重复**：last30days（条目 37 已有）。
