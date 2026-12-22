---
name: openstock_market_terminal
description: OpenStock 行情终端 · 开源彭博平替的核实档案：数据新鲜度真相表、免费额度打法、自托管路线与 AGPL 红线
---

# OpenStock · 开源行情终端接入参考

来源：用户 2026-11-26 主聊直发 GitHub 链接「沉淀学习」。仓库 Open-Dev-Society/OpenStock 一手核实于 2026-11-26（GitHub 仓库页 + 完整 README + MARKET_SUPPORT.md 全文）。本技能记录它真实能干什么、数据到底有多新、跟用户资产（GrokBot 交易台、全市场交易数据表）怎么接。

## 核实过的事实（仓库一手数据）

- **真实且活跃**：2025-09-28 建仓，22,084★ / 2,741 forks，272 commits、4 个 release。创始人 Ravi Pratap Singh（@ravixalgorithm），起点是 JavaScript Mastery 的股票 App 教程，后长成社区项目（Open Dev Society）。README 自述「13,000+ 注册用户」——项目方口径，未独立核实。
- **定位**：免费开源的行情平台，彭博终端平替：九个市场看板（美、印、德、加、澳、沙特、波兰、加密、外汇）、TradingView 图表（画线/斐波那契/全套指标，选一次全局生效）、公司财务与技术面、自选股（主表 50 只 + 10 个命名列表各 50 只）、价格提醒、每周 AI 新闻摘要邮件、公开页 `/s/<代码>`（标普 500 + 纳指 100 全部公司，免登录）。
- **提醒能力**：价格涨破/跌破目标价，或上穿/下穿 20/50/100/200 日均线；realtime 模式下每 5 分钟检查、邮件通知。均线值由 Yahoo Finance 免费日线收盘价算。
- **技术栈**：Next.js 15（App Router）+ React 19 + TypeScript + Tailwind v4 + shadcn/ui；Better Auth + MongoDB（Mongoose）；后台任务 Inngest；邮件 Nodemailer（Gmail 应用专用密码）；AI 摘要用 Gemini / MiniMax / Siray 任一密钥（可选）；情绪卡（Adanos）、新闻评分卡（AlphAI）均为可选第三方密钥，不配就没有这两张卡。
- **许可 AGPL-3.0**：修改、再分发或以 Web 服务形式部署，都必须以同一许可公开你的源码并署名原作者。自用没问题；**不能拿它做闭源收费产品**（FDE 交付物若基于它，必须开源）。

## 数据新鲜度真相（本技能的核心，README 与 MARKET_SUPPORT 原文核对）

免费数据源决定了上限，别被「real-time」字样误导：

| 口径 | 行情 | 提醒 |
|---|---|---|
| 官方社区站（免费） | 每小时刷新一次，全员共享 | 无 |
| 自托管 cached 模式（默认） | 每小时 | 无 |
| 自托管 realtime 模式 | 约 15 秒 | 有，邮件，每 5 分钟检查 |
| OpenStock Cloud（未上线） | 15 秒 | 有，$5/月 |

- realtime 模式要同时满足：用自己的 Finnhub 密钥 + 构建时设 `NEXT_PUBLIC_OPENSTOCK_DATA_MODE=realtime`（构建期定死，改了要重新 build）。
- **Finnhub 免费额度只有美股和加密（币安交易对）有报价与提醒**；外汇只有 TradingView 实时图、没有自有报价和提醒（**黄金 XAUUSD 不在提醒范围内**）；加拿大/澳大利亚图表延迟、无 Finnhub 定价；印度/德国日终数据；沙特/波兰靠 Yahoo Finance 延迟报价。
- **港股、东京、伦敦、韩国等：K 线图在嵌入组件里被 TradingView 封锁**，只剩财务/技术/公司资料；**A 股完全不在支持列表**。Finnhub 搜索能搜到全球代码，但搜得到 ≠ 有图有价。
- 免费额度叠加打法：`FINNHUB_API_KEYS` 可填多个免费密钥逗号分隔、自动轮换，每个 +60 次/分钟——与免费 LLM 网关的密钥池思路同构，可入免费额度雷达口径。

## 自托管路线（部署须用户点头后执行；Finnhub 注册属用户本人步骤，弹安全录入卡）

- **最低配置**：Node 22 LTS、MongoDB（免费 Atlas 集群或 Docker 自带）、一个免费 Finnhub 密钥。必填变量只有 `MONGODB_URI`、`BETTER_AUTH_SECRET`、`BETTER_AUTH_URL`、`FINNHUB_API_KEY`；Inngest、邮件、AI 摘要密钥均为可选后补。
- **Docker Compose**：官方预构建镜像 `ghcr.io/open-dev-society/openstock`（amd64 + arm64），应用 + Mongo 一条命令起；预构建镜像是 cached 模式，要 realtime 须自构建。
- **一键部署**：Railway（仓库自带 railway.json）、Vercel、RepoCloud、ZopDay；Cloudflare Workers 路线为实验性（vinext）。
- 社区站可直接免费用（openstock-ods.vercel.app），只是行情每小时一刷、无提醒——先试用再决定是否自托管。

## 与用户资产的关系（诚实定位）

- **GrokBot 24 小时交易台**：只能当外围盯盘/提醒层候选，且仅限美股与加密；交易台的核心品种黄金不在其提醒数据范围内，无 MT5/券商接口、无执行能力，数据延迟也不满足执行要求——**不能喂执行层**，SMC 信号与黄金数据仍走交易台自有通道。
- **全市场交易数据表 Space**：OpenStock 是功能完整的真终端，可作美股/加密盯盘的替代或补充；但它是独立网站不是 Space，且用户有「Spaces 不自动抓取」死命令，是否引入由用户拍板，不擅自替换。
- **FDE/设计参考**：一套完整的 shadcn 看板产品（看板、自选、个股页、提醒、邮件摘要齐全），做老板看板类交付时可作信息架构参考（配合 `ui_ux_pro_max`）；注意 AGPL 红线，只参考、不闭源套壳交付。

## 状态

- 2026-11-26：已核实、已沉淀为本技能、已记入学习沉淀台账（条目 40）。**未部署、未安装**；部署等用户点头，且 Finnhub 免费密钥由用户本人注册（弹卡录入），密钥不进聊天与记忆。
