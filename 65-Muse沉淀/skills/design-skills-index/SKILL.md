---
name: design_skills_index
description: Topinspo 设计技能目录索引 — 88 个设计类 Agent Skills（Taste/Review/排版/色彩/布局/动效/特效/无障碍八类）的策展清单与取用指南：含 5 个精读蒸馏（Anthropic 官方 frontend-design、最坏数据压测 break-ui、量化排版 better-typography、动效 animate、WCAG 合规）、反 AI 味集群、与本机既有设计技能的分工。只索引不安装，取用时去 GitHub 原仓库读原文。
---

# Topinspo 设计技能目录 · 索引与取用指南

来源：Topinspo（topinspo.design/skills），产品设计师 Ian 的个人策展站。2026-11-19 全页读完：共 **88 个**设计类 Agent Skill，全部是放在 GitHub 公开仓库里的 SKILL.md 指令文件（给 Claude Code / Codex / Cursor 等编程助手读的），本站只做目录与跳转，无价格、无付费墙。分类：Motion 动效 18、Effects 特效 16、Review 评审 14、Taste 品味 13、Color 色彩 7、Layout 布局 7、Accessibility 无障碍 7、Typography 排版 6。卡片上的星数是**来源仓库**的星数，不是单个 skill 的。

**本技能的定位：只索引、不安装。** 88 个全装进来只会互相打架（多套品味标准并存）。正确用法：按下面的取用指南挑 1–3 个，去原仓库读 SKILL.md 原文再用；真要常驻安装某个，先经用户点头。

## 精读 5 个（已读 SKILL.md 全文，蒸馏要点）

1. **frontend-design**（Anthropic 官方，仓库 197k 星）— 写代码前先定视觉方向：读现有品牌/设计，用 2–3 个词锁定方向（如「大胆编辑感」），先做决定再写代码。给三条默认方向及配套数值：颜色走 OKLCH、1 主色 + 1–2 辅助；字体 1–2 款、系统字体优先；动效 150–300ms、进入 ease-out / 退出 ease-in；附「不要做什么」清单（紫蓝渐变等模板化套路）与交付验证清单。与本机 `vibe_coding_visual_dictionary`（视觉词汇）互补：那个管「怎么描述想要的样子」，这个管「动手前的决策顺序」。
2. **break-ui**（Emil Kowalski，仓库 57.9k 星）— 对抗式压测：只做一件事，用最真实的**最坏数据**弄坏看起来正常的 UI。流程：先画出组件每个渲染值的来源与上限 → 拼最坏数据集（超长名、不断行邮箱、缺失字段、巨大数字、0 项、非拉丁文本、emoji）→ 在真实容器宽、320px、200% 缩放、深色/RTL 下看 → 按 Broken / Ugly / Fragile 分级报告并给修复方向。**只报告不修，等人点名再修**——与本机评测纪律（`agent_evaluation` 的暗卷、独立验收）同构，是 FDE 工作台交付前查真实脏数据的利器。
3. **better-typography**（Jakub Krehel，12.3k 星）— 可量化而非偏好的排版规则：字体少于 3 款；行高按角色（展示 1.1 / 标题 1.2–1.3 / 正文 1.5–1.6）；字距随字号（24px+ 约 −0.01~−0.02em）；正文行宽上限 60–75 字符；变化数字用 tabular-nums；移动端输入框 16px 防 iOS 缩放；字号用 rem。附 7 个参考文件与「问题—修复」对照表。做文档、海报、课件排版时可直接当检查表。
4. **animate**（Emil Kowalski）— 从零做动效的决策顺序：先判该不该动（装饰/反馈/引导才动）→ 定时长、缓动、属性；只动 transform 与 opacity；进入 ease-out、退出 ease-in、弹性用 spring；7 个常用配方 + 反模式清单（线性缓动、多属性同动、忽略 reduced motion）。
5. **accessibility-compliance**（Seth Hobson / wshobson，42.6k 星）— 5 个里最薄（51 行），是 WCAG 2.2 的要点指针：语义 HTML 优先于 ARIA、键盘优先、不禁用焦点样式、200% 缩放、live regions 播报；细则在仓库 references 里，适合当审计清单的目录页。

## 反 AI 味集群（本目录的一个主题簇，与条目 20 的「反 AI 味设计检查」同线）

- **impeccable**（Paul Bakaus，112k）— 一个 skill 包办界面塑形、点评、打磨与动画。
- **hallmark**（Hassan El Mghari，57.1k）— 给新页面一个「有意为之」的造型，读起来像经过设计。
- **design-taste-frontend**（Leon Lin，118k）— 从文案到间距逐项去通用 AI 味。
- **antislop-ui / antislop-layoutmobile**（Miqdad Badjuber，9.5k）— 颜色、布局、组件、动效、移动端网格逐项避开常见 AI 习惯。
- **no-ai-design-slop**（Meng To，7.7k）+ **audit-ai-design-slop**（同作者）— 一个去、一个查：识别让设计「一看就是生成的」默认选择。
- **anti-slop**（Gesso Build，94）— 对 HTML/CSS 跑几十项确定性检查，不靠感觉（与条目 20 的 security-audit-skill「确定性校验器」思路同型）。

注：impeccable 与 hallmark 在条目 20（GitHub Top10 帖）里只闻其名、未核实；本目录给出了作者与仓库星数，存在性得到旁证，但 SKILL.md 原文仍未逐个精读，引用时按「目录已收录、原文未精读」标注。

## 按用户场景的取用指南

- **FDE 客户材料 / 老板看板 / 工作台**：frontend-design（先定方向）+ break-ui（交付前脏数据压测）+ better-typography（排版检查表）。与本机 `diagram_design` 分工：那个管编辑风图表，这个管界面与流程。
- **Spaces / 网页产物**：animate（动效纪律）、responsive-design / better-layout（布局）、反 AI 味集群挑一个做交付前自查。
- **海报 / 演示 / 文档**：canvas-design（Anthropic，海报/视觉作品导出 PNG/PDF）、theme-factory（Anthropic，10 套主题统一装饰文档与幻灯片）、better-typography。
- **评审已有界面**：web-design-guidelines（Vercel，按规则逐行查）、interface-review（合并前抓 UI 回退）、ux-audit / ux-heuristics（可用性）。
- **重特效/3D**（一般用不上，知道在哪）：shader-dev、threejs-shaders、gsap 系列（GreenSock 官方三件：core / scrolltrigger / plugins）。

## 取用方式

- 每个 skill 的原文在 GitHub 对应仓库的 `skills/<名称>/` 目录（已核对的格式：github.com/<作者>/<仓库>/tree/main/skills/<名称>）；部分仓库支持 `npx skills@latest add <作者>/<仓库>` 一键装（emilkowalski/skills 的 README 明示）。
- 本机纪律：先读原文再用；不把上游 SKILL.md 整段复制进本机技能（蒸馏要点即可）；装常驻技能前经用户点头。

## 状态

- 蒸馏于 2026-11-19：全目录 88 条已逐条记录（见下附清单），其中 5 个精读全文，其余为目录简介口径、原文未逐个读。
- 星数为 2026-11-19 读取时的仓库星数，会变；引用前以仓库现值为准。
- 站方另有付费课程 Design Engineer Notes（denotes.dev）等推广，不在 88 个 skill 之内，未核实、未收录。

## 附：88 个 skill 全清单（按站内顺序；名称 — 分类｜作者 · 仓库星数 — 一句话）

1. frontend-design — Taste｜Anthropic · 197k — 先定视觉风格再写代码，去模板化。
2. break-ui — Review｜Emil Kowalski · 57.9k — 最坏数据压测组件。
3. better-typography — Typography｜Jakub Krehel · 12.3k — 量化排版规则。
4. theme-factory — Color｜Anthropic · 197k — 10 套主题统一装饰文档/页面/幻灯片。
5. responsive-design — Layout｜Seth Hobson · 42.6k — 全尺寸干净重排。
6. animate — Motion｜Emil Kowalski · 57.9k — 先判该不该动，再选曲线写动画。
7. algorithmic-art — Effects｜Anthropic · 197k — 可调、可复现种子的生成艺术。
8. accessibility-compliance — Accessibility｜Seth Hobson · 42.6k — WCAG 2.2 合规要点。
9. ui-ux-pro-max — Taste｜Next Level Builder · 151k — 风格/配色/字体搭配大库。
10. kubai-icons — Effects｜Kubai087 · 985 — 一致风格图标，悬停如实物。
11. web-design-guidelines — Review｜Vercel Labs · 34.4k — 按长规则清单逐行查 UI 代码。
12. web-typography — Typography｜wondelai · 2.7k — 网页字体选配与易读设置。
13. better-colors — Color｜Jakub Krehel · 12.3k — 调色板生成、token 命名、对比度测试全流程。
14. interaction-design — Motion｜Seth Hobson · 42.6k — 微交互、过渡与反馈打磨。
15. better-layout — Layout｜Jakub Krehel · 12.3k — 布局缩放保持分组与对齐。
16. anatomy — Effects｜Ryan · 28k — SVG 精细等距立体图画技术概念。
17. fixing-accessibility — Accessibility｜Julien Thibeaut · 11.2k — 修键盘/读屏的 HTML 缺口。
18. design-taste-frontend — Taste｜Leon Lin · 118k — 文案与间距逐项去 AI 味。
19. interface-review — Review｜Jakub Krehel · 12.3k — 合并前抓 UI 回退。
20. make-font — Typography｜Arlan Marat · 502 — 从喜欢的字体出发造自己的字体。
21. color-palette — Color｜Jeremy Dawes · 1.1k — 品牌色扩成无障碍全调色板（含深色）。
22. visual-design-foundations — Layout｜Seth Hobson · 42.6k — 视觉系统基础。
23. apple-design — Motion｜Emil Kowalski · 57.9k — 苹果式流畅物理动效带到 Web。
24. canvas-design — Effects｜Anthropic · 197k — 设计主导的海报/视觉作品，导出 PNG/PDF。
25. wcag-audit-patterns — Accessibility｜Seth Hobson · 42.6k — WCAG 2.2 审计（自动+手动）与修复。
26. impeccable — Taste｜Paul Bakaus · 112k — 塑形、点评、打磨、动画一包办。
27. improve-ui — Review｜Julien Thibeaut · 11.2k — 审计真实界面并出保风格修复计划。
28. typography-audit — Typography｜Matthew Blode · 210 — 字体加载、字阶、行宽、标点逐项查。
29. color-expert — Color｜David Aerne · 664 — 色彩空间、对比度、命名深度参考。
30. antislop-layoutmobile — Layout｜Miqdad Badjuber · 9.5k — 移动到桌面网格/溢出/点击目标守恒。
31. vercel-react-view-transitions — Motion｜Vercel Labs · 34.4k — React View Transition 原生感转场。
32. shader-dev — Effects｜MiniMax · 13.9k — 着色器：光线步进到流体粒子。
33. accessibility — Accessibility｜Addy Osmani · 3.1k — WCAG 2.2 审计并修复。
34. emil-design-eng — Taste｜Emil Kowalski · 57.9k — Emil 的打磨度评判法。
35. audit-ai-design-slop — Review｜Meng To · 7.7k — 审计生成式陈词滥调与已知 UI 缺陷。
36. kinetic-typography — Typography｜Arlan Marat · 502 — 大衬线字切 tiles 滑动散开。
37. algorithmic-color-palette — Color｜Dembrandt · 195 — 品牌色长出含灰阶的完整 UI 调色板。
38. alignment — Layout｜Raphael Salaja · 67 — 抓眼睛能感到却说不出的细微错位。
39. gestures — Motion｜Emil Kowalski · 57.9k — 拖拽滑动 1:1 跟手。
40. add-shader-cursor-trail — Effects｜Meng To · 7.7k — 光标半调闪烁轨迹。
41. accessibility-lead — Accessibility｜Community Access · 449 — 写 UI 前先引入无障碍检查。
42. hallmark — Taste｜Hassan El Mghari · 57.1k — 给新页面一个有意造型。
43. web-quality-audit — Review｜Addy Osmani · 3.1k — 速度、无障碍、SEO、整体质量审计。
44. modular-scale-typography — Typography｜Dembrandt · 195 — 单一比例定字号体系。
45. tailwind-theme-builder — Color｜Jeremy Dawes · 1.1k — Tailwind + shadcn/ui 主题（含深色）地基。
46. agency-grid-layout-minimal — Layout｜Meng To · 7.7k — 编辑网格、大字、安静标签的工作室风。
47. gsap-scrolltrigger — Motion｜GreenSock · 18.7k — 滚动联动/固定/scrub 官方指南。
48. threejs-shaders — Effects｜CloudAI-X · 4.3k — Three.js 自定义 GLSL 着色器。
49. keyboard — Accessibility｜Raphael Salaja · 67 — Tab 遍历报告键盘不可用控件。
50. baseline-ui — Taste｜Julien Thibeaut · 11.2k — 粗糙 UI 快速清理（间距/层级/字体）。
51. refactoring-ui — Review｜wondelai · 2.7k — 业余 UI 改成结构清晰有打磨感。
52. color-mode-and-theme — Color｜Dembrandt · 195 — 深/浅/切换的模式选择。
53. viewports — Layout｜Raphael Salaja · 67 — 多宽度多缩放测试并列损坏处。
54. fixing-motion-performance — Motion｜Julien Thibeaut · 11.2k — 修动画卡顿（抖动到重模糊）。
55. build-threejs-scroll-worlds — Effects｜Meng To · 7.7k — 滚动飞越 3D 场景。
56. alt-text-headings — Accessibility｜Community Access · 449 — alt 文本、标题顺序与地标。
57. antislop-ui — Taste｜Miqdad Badjuber · 9.5k — 全面避开常见 AI 设计习惯。
58. ux-audit — Review｜Jeremy Dawes · 1.1k — 像真实用户一样点真实应用找问题。
59. gsap-core — Motion｜GreenSock · 18.7k — 补间、缓动、交错、reduced motion 官方指南。
60. threejs-postprocessing — Effects｜CloudAI-X · 4.3k — Three.js 辉光、模糊等后期特效。
61. no-ai-design-slop — Taste｜Meng To · 7.7k — 去掉「一看就是生成的」默认选择。
62. ux-heuristics — Review｜wondelai · 2.7k — 经典启发式可用性检查与排序。
63. scroll-craft — Motion｜Nate Herk · 5.2k — 围绕一个亮点时刻的滚动落地页。
64. shaders-cursor-ripples — Effects｜Meng To · 7.7k — 光标穿图流体涟漪。
65. interface-design — Taste｜Oyindamola Akinleye · 6k — 仪表盘、设置等密集产品 UI。
66. userinterface-wiki — Review｜Raphael Salaja · 955 — Web UI 实践深度清单。
67. animation-principles — Motion｜iart-ai · 242 — 经典动画原理救僵硬动效。
68. pixel2motion — Effects｜NolanLai · 2.7k — 位图 logo 转 SVG 再动画化。
69. make-interfaces-feel-better — Taste｜Jakub Krehel · 4.1k — 让界面显完成度的小工程细节。
70. design-everyday-things — Review｜wondelai · 2.7k — 用 affordance/反馈解释难懂 UI。
71. gsap-plugins — Motion｜GreenSock · 18.7k — Flip/Draggable/SplitText 插件官方指南。
72. holo — Effects｜Arlan Marat · 502 — 指针倾斜的彩虹箔全息卡片。
73. hue — Taste｜Dominik Martin · 920 — 从品牌/参考出发写新的设计语言 skill。
74. ui-review — Review｜Arlan Marat · 502 — 上线前点评屏幕/流程并排序损坏项。
75. motion-art-direction — Motion｜iart-ai · 242 — 动态图形的动效语言与艺术方向。
76. ambient-section-particles — Effects｜Meng To · 7.7k — 区块内轻量漂浮粒子层。
77. brand-visual-language — Taste｜Dembrandt · 195 — 形状、圆角、图标风格配品牌性格。
78. motion-design — Motion｜LottieFiles · 3.3k — 时序、缓动与编排规则。
79. visual-emphasis-and-hierarchy — Review｜Dembrandt · 195 — 尺寸/颜色/粗细/位置突出主操作。
80. liquid-metal — Effects｜Arlan Marat · 502 — 单词变熔融铬金属的 WebGL 着色器。
81. anti-slop — Review｜Gesso Build · 94 — HTML/CSS 几十项确定性设计检查。
82. micro-interaction — Motion｜iart-ai · 96 — 悬停/按压/开关/toast 的灵敏反馈。
83. icon-set-generator — Effects｜Jeremy Dawes · 1.1k — 项目定制一致 SVG 图标集。
84. make-motion — Motion｜Arlan Marat · 502 — 产品转发布/功能视频。
85. svg-animation — Motion｜iart-ai · 96 — SVG 描线、路径变形、动画图标。
86. ai-lights — Effects｜Arlan Marat · 502 — 发光变形边缘展示 AI 正在工作。
87. ui-animation — Motion｜Matthew Blode · 210 — 界面动效设计、审计与时序把握。
88. page-transition-animation — Motion｜iart-ai · 96 — 页面/路由平滑转场（含 View Transitions）。
