# Vibe Coding Visual Dictionary — 网页设计词典

Source (bookmarked 2026-11-09 at 古大's request): Adrian Punk (@AdrianPunk115), 《Vibe Coding 视觉词典》 —
上篇（布局/结构/导航/组件）: https://x.com/AdrianPunk115/status/2084538166577602899
下篇（滚动/反馈/风格/高级效果）: https://x.com/AdrianPunk115/status/2084932520953753985
This skill distills the terminology system and working method. The author's verbatim per-term prompts live at the source links; do not reproduce them wholesale — compose fresh briefs from the vocabulary below.

## Core method

Never accept vague design words ("高级、简洁、有设计感") as a spec. Decompose every web page into eight questions and answer each with named terms + concrete parameters before building:

1. **Layout 布局** — 内容怎么排（分几区、各占多少、如何对齐）
2. **Page Structure 页面结构** — 用户先看什么、后看什么（区块顺序与权重）
3. **Navigation 导航** — 用户如何移动、跳转、切换、回到重要位置
4. **UI Components 组件** — 用户如何点击、展开、输入
5. **Scroll & Motion 滚动与动作** — 内容何时出现、页面节奏如何建立
6. **Feedback & Loading 提示与加载** — 等待、成功、失败、空白时给什么反馈
7. **Visual Styles 视觉风格** — 整体属于哪种设计语言（只选一套主风格，不堆流行效果）
8. **Advanced Effects & Quality 高级效果与体验** — 3D/过渡/高级交互的取舍，兼顾性能与可访问性

Workflow when 古大 asks for a website/page/space: pick terms per dimension → state parameters (widths, columns, px values, ms timings, palette) → write the brief in the template below → build → self-check against the quality rules.

## Term index (80)

**布局**: 单栏布局（纵向居中阅读流） · 多栏布局（左右分区并排） · 网格布局（行列对齐的卡片阵列） · 卡片布局（同类信息装卡并列） · 全屏布局（铺满视口沉浸展示） · 分割布局（一侧视觉一侧文案） · 居中 Hero 布局（标题与按钮全居中） · 分层 Hero（信息与视觉左右互补） · Bento 布局（大小卡拼成便当格，比例种类 ≤3） · 仪表盘布局（数据区块分格总览）

**页面结构**: Hero Section（首屏主张+主次 CTA） · Navbar（顶部/左侧常驻入口） · Footer（底部信息与订阅） · Features Section（核心能力分块并列） · Social Proof（数据+真实评价建信任） · CTA Section（单一明确的下一步） · Pricing Section（套餐并排对比，推荐档高亮） · FAQ Section · Portfolio/Gallery（成果集中展示+筛选） · Contact Section（表单与联系入口）

**导航**: 顶部导航 · 侧边导航（后台/文档，约 240px） · 底部导航（移动端拇指区） · 面包屑（层级路径，移动端只留上一级） · Tabs（页内切换不跳页） · Accordion（逐项展开，长列表收纳） · Dropdown Menu · Mega Menu（整面板多列分类） · Hamburger Menu（移动端折叠） · Search Bar（内容多时必备）

**组件**: Button（分三级：主/次/文字，高度约 44px、圆角 8px） · Input Field（标签在上，约 48px 高，焦点变色、错误就近提示） · Modal（居中弹窗，遮罩+Esc 关闭+焦点锁定，不承载整页） · Tooltip/Popover（短提示 ≤200px，移动端改点击） · Toggle Switch（开/关，如深色模式） · Select 下拉选择器 · Slider（数值拖动，移动端触控高度 ≥24px） · Progress Indicator（步骤/阅读进度） · Pagination（长列表分页，移动端只留上一页/当前/下一页） · Carousel（箭头+圆点+手势，悬停暂停，间隔约 5s）

**滚动与动作**: Scroll Reveal（入视口淡入+上移约 16px，400—600ms，同组轻微错峰） · Parallax（仅局部、幅度小，移动端降级） · Scroll Progress Indicator（顶部约 3px 细线） · Scroll Snap（横向卡片翻页对齐，不劫持整页滚动） · Horizontal Scroll（露出一部分下一张作提示+箭头） · Infinite Scroll（IntersectionObserver 哨兵续载+骨架+失败重试+保存滚动位置） · Marquee（无缝慢速循环，悬停暂停） · Hover Micro-interaction（上移约 4px/边框变色/图片 1.03，180—240ms，focus 要有同等反馈） · Staggered Animation（间隔约 70ms，总等待 ≤300ms，只播一次） · Scroll-driven Animation（进度由滚动决定，优先 CSS animation-timeline，不支持则 IO 降级）

**提示与加载**: Skeleton Screen（与最终布局同尺寸的占位） · Lazy Loading（首屏不 lazy，其余 img/iframe lazy+预设尺寸防跳动） · Loading Spinner（只放局部，配文字，久等给说明与取消） · Progress Bar（确定型，只进不退，role=progressbar） · Loading Button（提交后禁用防重复、保持宽度、终态明确） · Empty State（解释为何为空+下一步按钮，筛选无果与初始为空分开写） · Error State（标题+原因+Retry+返回路，保留已加载内容，role=alert） · Retry State（只重做失败的那一项） · Optimistic UI（先更新后请求，失败回滚；不可逆/高风险操作禁用） · Inline Validation（blur 后就近报错并给改法，不在首字符就报错）

**视觉风格**: Minimalism 极简（留白与层级立秩序，单一强调色） · Editorial 编辑杂志风（大标题、窄栏、编号、引语） · Swiss 瑞士风（严格网格、左对齐无衬线、有限色） · Glassmorphism 玻璃拟态（blur 约 16px 的半透明层叠，正文区保对比，克制使用） · Neo-brutalism 新野兽派（粗边框、硬阴影、大字、高对比） · Dark Mode 深色模式（不用纯黑，强调色提亮，color-scheme 同步） · Monochrome/Duotone 单双色系统 · Gradient Mesh 网格渐变（低饱和柔和色团，文字区保持平静） · Grain/Noise 颗粒噪点（极轻，避开正文与表单） · Neumorphism 新拟态（仅局部小控件，保焦点轮廓）

**高级效果**: Custom Cursor 自定义光标（桌面画廊，触屏禁用，留原生后备） · Magnetic Button 磁吸（偏移 ≤6px，不逃出点击区） · 3D Tilt Card（旋转 ≤5deg，离开归位） · Spotlight Hover 聚光灯（径向光斑只罩当前卡，亮度克制） · Image/Text Mask 蒙版（background-clip:text，不支持则实色回退，文字保持语义化） · Clip-path Reveal（约 500ms，只播一次） · WebGL/Three.js Hero（限几何与像素比，页面隐藏暂停，低性能/不支持给静态图） · View Transitions（共享元素 300—450ms，不支持则正常导航，不动焦点与返回行为） · Reduced Motion（见质量规则） · Performance Budget（见质量规则）

## Brief template (compose in this shape, parameters filled in)

用哪个布局词 + 关键尺寸（最大宽度、栏宽、列数、桌面/移动各几列、图片比例、间距与圆角）
区块按出现顺序列全（Hero → Social Proof → Features → … → CTA → Footer），每块写清内容与主次
导航形态 + 桌面/移动的折叠规则 + 当前页标识方式
逐个组件的规格（尺寸、状态、键盘行为）
动效清单 + 每项的幅度/时长参数
骨架/懒加载/各类状态（空、错、重试、提交中）分别怎么处理
主风格一个 + 配色（背景/正文/强调）+ 字体与留白原则
只列选用的，并写明降级与回退
语义化 HTML、现代 CSS、少量 JS；优先平台原生能力（Scroll Snap、animation-timeline、IntersectionObserver、原生 lazy、View Transition API）

## Quality rules (always apply)

- 响应式：移动端一律收敛为单列/堆叠，导航折叠，内容不溢出；先定移动端再放大到桌面。
- 可访问性：所有交互键盘可达、焦点状态清晰、屏幕阅读器有状态播报（live region）；不只依赖 hover 或颜色传达信息。
- Reduced Motion：只要用了动效就必须支持 prefers-reduced-motion — 关视差/磁吸/倾斜/自动轮播/大过渡，Reveal 改直接显示或短淡入，功能与状态反馈一样不能少。
- 性能预算：立项先定上限 — 移动端首屏 JS 约 ≤170KB gzip、字体 ≤2 个家族及必要字重、首屏图用现代格式压缩、WebGL 延迟加载；用 Lighthouse 或等价检查守住。
- 风格纪律：一站一套视觉系统，颜色数量受控；效果服务内容，不为炫技牺牲首屏加载与可读性；动画不隐藏重要内容，也不是完成任务的必要条件。
- 命名防误读： brief 里的人名/品牌名只是署名，不要被字面联想成某种视觉风格（原文作者特意为其名字作了此提醒，属通用教训）。
