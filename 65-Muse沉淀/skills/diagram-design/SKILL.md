---
name: diagram_design
description: 编辑风图表设计法（Diagram Design 蒸馏）——让 Agent 画出能直接发表的架构图/流程图/组织图：一套写死的审美规矩（单一强调色、1px 细线、无阴影、4px 网格、删繁就简）+ 语义模式先于视觉类型 + 品牌令牌化 + 导入重绘四旋钮 + 保真台账。源出 cathrynlavery/diagram-design（MIT，上游本身即一个 Agent Skill，可整包安装）。
---

# Diagram Design · 编辑风图表设计

蒸馏自 GitHub `cathrynlavery/diagram-design`（作者 Cathryn Lavery / LittleMight；2026-04-16 建仓，2026-11-14 查时约 67k★、465 commits、MIT）。上游本身是一个完整的 Agent Skill 包（SKILL.md + references + scripts + assets），可整包安装到 Claude Code / Codex / Cursor / Copilot / Pi 等宿主；本技能只蒸馏其方法与规矩，不复制原文。标题写 45 种图、README 正文与图库为 50 种（编号 01–50），引用数字时以 50 为准并注明出入。

## 解决什么问题

让 LLM 直接画架构图/流程图，出来总是「通用圆角框 + 渐变 + 阴影」的 AI 味成品，和发布方的品牌、文档气质对不上，改图又要去 Figma 里耗半小时。上游的判断是：**模型不缺理解，缺的是品味——把品味写成规矩，它就画得出能直接发表的图。** 定位是「要发表的那张图」，不是「活在 Git 里天天改的那张图」。

## 核心产出形态

- 一张图 = **一个自包含 HTML 文件**（内联 SVG），双击即开、无构建步骤、无外部图片依赖；除 Google Fonts 外无网络请求，选系统字体则零请求。
- 每种图有三种静态变体：minimal light / minimal dark / full-editorial。
- 可导出 SVG（抽出 svg 节点并注入字体，可进 Figma/Illustrator）与 PNG（Playwright 渲染，默认 2×）。

## 设计系统（写死的规矩，这是全套的灵魂）

1. **单一强调色**：accent 只给全图最重要的 1–2 个焦点元素，其余一律墨色/灰阶。强调色泛滥 = 没有强调。
2. **1px 细线、无阴影、圆角 ≤10px**。阴影和大圆角是 AI 味的主要来源。
3. **4px 网格**：所有坐标、宽高、间距必须能被 4 整除。作者称此条「不可谈判」，是图不像 AI 生成的关键。
4. **三字体分工**：衬线（Instrument Serif）只给标题与斜体批注；无衬线（Geist）给节点名；等宽（Geist Mono）只给技术性子标签（端口、URL、字段类型）——等宽是内容属性，不是「开发者美学」的万能贴纸。本机落地时可换成气质相近的中文字体组合，但分工不变。
5. **删除是最高质量的动作**：每个节点都要挣得自己的位置；目标密度 4/10，宁空勿塞。
6. **语义令牌，不写死色值**：全文只用角色名（paper / ink / muted / paper-2 / accent / link），具体值集中在一张 style-guide 表里，换品牌只换表。

## 工作流（先声明，后落笔）

1. **语义模式先于视觉类型**：先判断这张图在表达什么行为，再选图型。上游内置 9 个路由模式：扇入队列与瓶颈、重复阶段槽、非结构化输入变换、成对策略轨迹、安全铺装路、治理目录、补偿性安全层、可追溯块分解、生命周期阶段图。每个模式自带触发条件、预算与反模式。
2. **动手前先声明**：选定类型、模式、尺寸、计划删减什么，先说出来再画。
3. **渐进加载**：画哪种图只读哪一种的参考（SKILL.md + 一个 type-*.md），上下文保持紧。
4. **自检**：上游带 self_check.py 与几何校验（查标签/连线/端口重叠与裁切）；本机无上游脚本时，至少人工过一遍：网格对齐、无阴影、强调色 ≤2 处、字号合规。

## 图型库（50 种，按用途速查）

- 系统类：架构、IT 现状、部署、依赖图、高层总览、架构增量（Before·Changes·After 台账式对比）
- 流程类：流程图、时序、状态机、泳道、Process（多角色顺序流）、步骤轨
- 数据类：ER/数据模型、数据库模式、数据流、Medallion 分层、Sankey、热力图、Treemap、柱/线/散点/雷达/极坐标/瀑布、Unit Grid
- 组织与产品：组织图、树、嵌套、层栈、金字塔/漏斗、Venn、象限、Wardley 图、用户旅程、服务蓝图、故事地图、看板、甘特、时间线、鱼骨、需求追溯、事件建模、SBGN（生物过程专用）
- 特殊：爆炸轴测、轴测平面（户型/园区）
- 变体归并：Line 含 slopegraph/ridgeline/streamgraph/bump；Scatter 含 bubble/beeswarm/box；Treemap 含 marimekko；Dependency 含 arc。

## 品牌接入（Onboarding）

给一个网址即可把图变成「你家的图」：抓首页 → 抽主色板与字体栈 → 映射成语义令牌（body 背景→paper、正文色→ink、次要文字→muted、卡片→paper-2、最常用品牌色/CTA→accent、h1 字体→标题、正文字体→节点名、代码字体→子标签）→ 给出拟变更 diff → 确认后写入 style-guide → 产出**保真回执**（采样 URL、各角色确切值、字体与来源、兜底项）。
配套纪律：
- **写令牌前自动查 WCAG AA 对比度**：正文角色 ≥4.5:1、关键标记 ≥3:1，不达标就提调整值并说明理由。
- **首次门禁**：新项目里 style-guide 还是默认值时，先停下问「跑品牌接入 / 手填令牌 / 用默认」，不许默默把默认皮肤的图塞进品牌项目。
- **多客户**：品牌存为命名 profile，项目根放 `.diagram-design` 标记写 `profile: <slug>`，各项目读各自品牌，互不覆盖。
- **无障碍默认**：每张 SVG 带 role="img"、aria-labelledby、title/desc 槽位，ID 按图加前缀防同页冲突。

## 导入重绘（四旋钮 + 保真台账）

能把现成的 draw.io（.drawio/.xml/内嵌 png/svg，含压缩载荷）、Mermaid（.mmd 及 Markdown 围栏块）、Excalidraw（仅 .excalidraw/.json 场景文件）、PlantUML（仅时序与类图，纯文本解析、不跑运行时）**重绘**成这套设计系统。
- **带得走的**只有：组件、关系、分组、方向。源坐标、源色板、源字体、源布局一律不继承。
- **四旋钮**决定成品适配去处：
  - Format：html / svg / png / html+png
  - Size：doc-inline / doc-wide / slide-16x9 / slide-4x3 / social-og / social-square / print-a4/a3/letter 横版 / fit——同时改 viewBox **和字号阶梯**（投影幻灯片节点名 16px，文档内嵌 12px）
  - Detail：faithful（≤24 节点）/ balanced（≤12）/ simplified（≤7），按固定降级梯子删：装饰 → 重复 → 叶簇 → 基础设施
  - Audience：engineer / mixed / executive——改的是**措辞**不是数量：`Auth Service / JWT · RS256 · :8443` → `Auth Service / token check` → `Sign-in`
- **每次导入必附保真台账**：哪些被合并、折叠、丢弃、完整保留，逐项列明（例：`12 源节点 → 8 实画；折叠：「Token valid?」判定 → 边标签；丢弃：1 张未连线便利贴`）。不许静默删改。

## 动效（可选，默认关）

模式 none / reveal / step / loop；第一帧必须是完整静态图；reduced-motion 时直接显示完整静态帧并禁用播放控件；默认 none——普通产出静态、无脚本。

## 什么时候不要画、不要用这套

- 活在 Git 里、每个迭代都改的图 → 用 Mermaid（可 diff、GitHub 直渲染）。
- 推文/终端里的快速文本图 → 用文本图工具。
- 任何「列举」→ 表格或列表；前后对比 → 表格；只有一个框的「图」→ 直接写那句话。
- 落笔前总门禁：**读者从这张图学到的，比读一段写得好的文字更多吗？不是，就别画。**

## 作者自陈的短板（引用时要带）

- 产出质量取决于所用模型；同一提示两次布局可能不同。
- 产物不是可编辑源格式：不能在 PR 里 diff 文本，也没有画布可以拖框。要反复手改的图别走这条路。

## 与我们现有工作的接法

- 给老板/客户的架构图、方案图、汇报图：正合大古老师的对外呈现规矩（专业、浅色、咨询风，不要 AI 味）；FDE 工程规范里的系统图、行业包里的业务链全图、老板看板示意图都可按本法出图。Audience 旋钮天然对应「老板版（executive）vs 工程版（engineer）」两种措辞。
- 与既有技能 `agent_visualization_design`（节点图式 Agent 平台 UI 设计）和 `vibe_coding_visual_dictionary`（网页设计词）互补：那两个管产品界面，本技能管静态发表图。
- 上手路径二选一：① 只用本蒸馏版规矩，由 Muse 直接按规矩手写 HTML+SVG（轻量、零安装）；② 整包安装上游（MIT，可商用）——Pi：`pi install https://github.com/cathrynlavery/diagram-design`；通用：`npx skills add cathrynlavery/diagram-design`；装后自带 50 型参考、脚本自检与导入器。安装与否由大古老师拍板，本技能落盘时未安装。

## 来源

- 仓库与 README 全文（2026-11-14 一手读取，1215 行）：https://github.com/cathrynlavery/diagram-design
- 官网 diagramdesign.dev；图库 cathrynlavery.github.io/diagram-design
- 许可：MIT（仓库 LICENSE）；图标部分：Tabler Icons（MIT）、Simple Icons（CC0）——随上游整包使用时留意其 THIRD_PARTY_LICENSES.md。
