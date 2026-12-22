---
name: osiris_osint
description: OSIRIS —— 开源实时全球情报仪表盘（MIT），航班、卫星、船舶、17,000+ 公共摄像头、地震、野火、新闻、冲突区、制裁名单全在一张 WebGL 地球上，外加 RECON 侦察工具箱与自带 Key 的 OI 预测引擎。仓库已核实（11,987★/MIT/最新 v5.0.0）。用户 2026-12-03 发来的链接是一组预设图层，实测计数见正文。只沉淀、不部署、不跑。
---

# OSIRIS · 开源实时全球情报仪表盘

来源：GitHub 仓库 `simplifaisoul/osiris`（2026-12-03 用户发来 osirisai.live 链接「沉淀」）。仓库已一手核实：**11,987★ / 2,499 forks / MIT / 2026-05-12 建仓 / 382 commits / 唯一发行版 v5.0.0（2026-09-28 打 tag）/ 默认分支 master / 最后推送 2026-11-02**。一句话：**把二十多种公开实时数据源画在一张 GPU 地球上，再加一套浏览器内的侦察工具箱**——开源版的态势感知台，被媒体称为免费的 Palantir 平替。注意别认错：OSIRIS AI（osirisai.com）是无人机操作系统，osiris-code.github.io 的 OSIRIS 是等离子体物理 PIC 代码，都不是这个。

## 它是什么

- 浏览器里直接打开就能用的免费仪表盘：**https://osirisai.live**，不用账号、不用安装、不用付费（项目靠 Patreon、Ko-fi 与周边维持）。
- 技术栈：Next.js 16 + TypeScript，前端 WebGL 渲染（README 称 MapLibre GL；2026-12-03 实测 live 站渲染的是一颗 Cesium 3D 地球）；数据经 Next.js API 路由聚合，核心 feed 全部走公开免 Key 源。
- **16 个可开关数据层**，带实时实体计数；按需加载、只加载可视区域的数据；自称 60fps、数千实体同屏。

## 各层与数据源（README 原表）

| 领域 | 规模 | 来源 |
|---|---|---|
| 航空 | 民航、私人、军用、公务机 | OpenSky Network |
| 海事 | 39 个全球港口、10 个咽喉要道 | 静态海军情报（**手维护快照，不是实时 feed**） |
| CCTV | 17,000+ 摄像头 | TfL、WSDOT、Caltrans、ODOT、MDOT、香港运输署、台湾公路局、NZTA、荷兰 Rijkswaterstaat、公共网络摄像头等 |
| 地震 | 实时 M2.5+ | USGS 地震 API |
| 野火 | 活跃热点 | NASA FIRMS |
| 新闻 | 24/7 直播流 | 23 家全球播报机构 |
| 天气 | 严重事件 | NASA EONET |
| 太空 | 太阳天气、卫星 | NOAA SWPC、N2YO |
| 网络 | CVE 威胁、漏洞扫描 | NVD、自研扫描器 |
| 冲突 | 15 个策展区域 + 点名它们的头条 | 手维护区域清单，BBC / 半岛 / 纽约时报世界版 feed |
| 加密 | BTC + ETH 钱包追踪、OFAC SDN 匹配 | blockstream.info、Blockscout、OpenSanctions |
| 制裁 | 人 / 机构 / 船只 SDN 检索 | OpenSanctions（美国 OFAC SDN 镜像） |
| Telegram 情报 | 公共频道帖子地理定位 | `t.me/s/<频道>` 网页预览，无需 Bot API 与 MTProto |

**诚实口径**：海事层与冲突层是手维护的静态清单，不是实时测量——引用时必须说明。摄像头数量各处说法不一：README 写 17,000+，媒体 2026-10-17 称约 41,700，2026-12-03 实测 live 站显示 71,336——计数随时间与口径变，别当固定数引用。

## 用户发来的链接：预设图层与实测

用户链接是一组 `?layers=` 预设：maritime、satellites、cctv、cctv_previews、live_news、earthquakes、global_incidents、day_night、cables、sdk_sea、sdk_air、sdk_naval、wind_controls、rain_controls。2026-12-03 00:57–00:59 CST 只读实测（未登录、未输密钥、未改设置）：

- 应用加载后自动丢弃了被污染的最后一个参数（`rain_controls` 与用户指令词「沉淀」粘连成无效 token），地址栏只剩 13 个图层参数，以 wind_controls 结尾；顶部显示 LIVE、91,377 entities、13 LAYERS。
- 逐项核对：maritime 开（船舶 62、航线 296）；satellites 开（全部卫星 18,586，Starlink 11,191 等子项关）；cctv 开（71,336）；cctv_previews 开（Live Previews 子开关 on）；live_news 开（15）；earthquakes 开（58）；global_incidents 开（166）；day_night 开（昼夜循环 on）。
- **三项无法在 UI 内核实**：cables、sdk_sea、sdk_air、sdk_naval 只出现在 URL 参数里，面板中无对应行与计数。站内文档 `/docs` 的「Polybolos SDK」一节说明：该 SDK 用于把外部平台的实体推送进 Common Operating Picture（POST `/api/sdk/ingest`，示例 domain:"SEA"、entityType:"TRACK"，含经纬度、航向、航速、threat、classification、confidence）；只读 GET `/api/sdk/ingest` 当时返回 `entityCount: 0`，即没有任何 SDK 接入实体。sea / air / naval 按名称与文档推断应为 SDK 接入实体的海、空、海军三个域——**属于推断，未经 UI 证实**。
- wind_controls 很可能对应 Wind 图层下的 Time Controls 子开关（当时为开启），Wind 本体与 Rain 均关闭，地图上无风/雨粒子效果；rain_controls 未生效。
- 航班：本次链接未开航空层，面板中无航班计数；不要把媒体说的「10,000+ 航班」当成此次所见。

## RECON 工具箱（21 个工具，实测所见）

PORT SCAN（TCP 连接扫描 + 服务指纹）、VULN SWEEP（对照 NVD 的 CVE 扫描）、SHODAN IOT、BGP ROUTE、MAC ADDR、DNS（A/AAAA/MX/NS/TXT/CNAME 全量解析）、WHOIS（注册数据，自动对照 OFAC SDN）、CERTS、SSL/TLS（证书链分析）、SUBDOMAINS、HEADERS、TECH DETECT、USERNAME、GITHUB RECON、PHONE INTEL、FINGERPRINT、THREATS、DATA LEAKS、CHAIN INTEL、DONBOT，另有 GLOBAL SWEEP、SELF TRACK、IP/主机名输入框。

**红线（双用途工具）**：端口扫描与漏洞扫描只对自己拥有或明确授权测试的系统用，对别人的系统跑可能违反计算机滥用法；WHOIS 与 IP 情报会自动对照 OFAC SDN 并弹出提示；摄像头层只接交通部门已公开的 feed，不是私人监控网。

## OI —— 预测引擎（自带 Key，花的是你自己的钱）

- **OI Assist**：按 O 对地图说话（可打字可语音），它飞到你说的地方、打开相关图层、标出实时目标（航班、军机、船舶、地震、火灾、天气、新闻、摄像头、卫星），读市场、开面板、启动预测。**Key 存在你自己浏览器里，随请求发在 header 中，不存服务器**。
- **OI Forecast**：受社区 Pythia 与 MiroFish 启发的预测引擎：先从可核查来源（新闻、价格、预测市场、实时 feed）调研，再把塑造结果的各方放进多个平行模拟世界里对抗，最后由报告 Agent 拿人群价格与统计基线加权，给出带校准的预测，每条主张都链向来源；整个过程在地球上实时播放。可自带文件（CSV/JSON/Markdown/文本/日志/网页）或粘贴最多 100,000 字。
- 支持的 Key：OpenAI、Anthropic、Google Gemini、OpenRouter、Groq、DeepSeek、xAI、Mistral、Qwen。
- 程序接口：REST API `/api/oi`（SSE 实时流）与 MCP 服务器 `/api/mcp`，Agent（Hermes、Claude、Cursor 等）可跑预测、操控与读取情报。文档见站内 `/docs`。

## 其他能力

- **直播网络**：23 路 24/7 新闻直播（NBC、CBS、ABC、Sky News、半岛、France 24、NHK、WION 等），点地图上的新闻点即开直播。
- **Telegram 情报层**：默认 5 个策展频道（英文 + 俄乌战报），可用 `OSIRIS_TELEGRAM_CHANNELS` 覆盖；帖子按多语言地名辞典（英文 + 西里尔文 + 阿拉伯文）地理定位后画在地图上。
- **加密钱包情报**：BTC 查 blockstream.info（Esplora API，免 Key）、ETH 查 Blockscout 公共实例，每次查询都对照 OFAC SDN 受制裁地址清单（镜像自 `0xB10C/ofac-sanctioned-digital-currency-addresses`），命中者在 RECON 面板显示红色 **SANCTIONED — OFAC SDN** 徽章。
- **OFAC SDN 对照**：RECON 内有独立 SANCTIONS 标签页，全文检索人、机构、船只、飞机；数据来自 OpenSanctions（CC-BY 4.0），约 7MB 缓存于内存 24 小时。
- **冲突区监测**：15 个区域分三档——现役战争：乌克兰、加沙、苏丹、缅甸、刚果（金）、也门；高度紧张：叙利亚、黎巴嫩、萨赫勒、索马里、红海；升级：台海、朝韩非军事区、伊拉克、埃塞俄比亚。每区列出点名它的当前世界新闻头条（带媒体与链接）；头条不画成点，地理编码事件请开 GDELT Events 层。
- **Texas CCTV**：德州 TxDOT ITS 快照接入（刷新 JPEG，非视频流）；`/api/cctv?region=texas` 只取德州。
- **Save an Area**：画一个区域，找出其中的全部摄像头，可导出 GeoJSON。
- 性能：相对初版边缘请求减少 75%，稳定数据 15–30 分钟轮询，静态数据内存直出，`layerFetchedRef` 防重复请求。

## 部署（只沉淀、不部署——本节是资料，不是执行）

- 官方在线版免部署。自己跑：`git clone https://github.com/simplifaisoul/osiris.git && cd osiris && npm install && npm run dev`，开 http://localhost:3000；或 Docker：`cp .env.template .env && docker compose up -d`；预构建镜像 `docker pull ghcr.io/simplifaisoul/osiris:latest`（多阶段 node:22-alpine 独立构建，约 220MB，非 root；compose 自带 CasaOS 元数据，一键装到 CasaOS；容器恒监听 3000，改发布端口用 `.env` 里的 `OSIRIS_PORT`）。
- **核心 feed 全部免 Key 可用**；`.env.template` 复制为 `.env` 后只填需要的项。OI 预测要自带模型 Key——那是他自己的 Key 在花钱，开之前必须先问他。
- 隐私：设置与 Key 只存浏览器；OI Forecast 的分享链接在服务器上只保留 3 小时，任何拿到链接的人都能打开。

## 与用户现有工作的接口

- **机会雷达 / 全球监测**：公开情报一屏看尽，适合盯全球热点、航运咽喉、地震火災；与 `horizon_news_radar`（自建新闻雷达）互补——Horizon 是按赞/播放打分的民意简报，OSIRIS 是实时地理态势。
- **FDE / 客户情报**：公开数据源的聚合方式可作参考（多源归一 + 地图呈现），但 maritime 与冲突层是手维护快照，不能当实时证据交给客户。
- **Agent 接入**：MCP 服务器 `/api/mcp` 是让 Agent 直接读 OSIRIS 情报的口子；要接进他的 Agent 军团须自托管实例，部署地与 Key 归属待他拍板——在此之前不承诺。
- **未部署**：按 2026-12-02 起的默认规矩（只沉淀成技能，不部署、不跑），本次未安装、未运行任何代码；在线版是公开站点，读它不算部署。
