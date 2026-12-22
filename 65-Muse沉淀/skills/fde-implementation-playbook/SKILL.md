# FDE 实施手册 — 企业 AI 自动化改造的实现蓝图与新手路线

Source (studied 2026-11-11 at 大古老师's request, learning-inbox item 11): Douyin video 7706434551669749412 by 香樟君的香 (published 2026-11-10), 《探访在深圳做FDE，帮企业做AI自动化改造的老板》 (3:50). **Read limits (important): the web player was blocked by an undismissable login modal and muted, so no audio transcript was obtained; the case list below comes from Douyin's official AI chapter summary + page metadata + visible comments. The video names NO tools, models, frameworks or client names anywhere in the readable text.** Therefore: the video-verified facts are only (a) the five case types, (b) the method statement, (c) the pricing. **Every implementation blueprint below is Muse's reconstruction from standard 2026-era FDE practice — how this class of system is normally built — NOT a disclosure of what that company actually used.** FDE = Forward Deployed Engineering （前线部署工程， Palantir 首创的模式）.

## Video-verified facts

- The method (the video's own definition of FDE vs ordinary workflow work): **first map the client's business background and process chain, get the chain straight, then build customised tools to retrofit it** — discovery before tools.
- Cases shown: (1) 超级智能体工作台 — an agent workbench with an auto-built management "cockpit", HR functions consolidated into one workbench, one-click operation; (2) 地产客户 AI 实时评分 — aggregates client chat records, scores lead quality in real time; (3) 内容聚合平台 — AI automatically writes copy, "shoots", edits and publishes content; (4) 服装行业 AI 生成草图 — AI-generated design sketches saving veteran designers' drawing time; (5) 小红书全自动获客 — replicates viral post patterns ("复制爆款"), aggregates leads.
- Pricing (chapter summary): custom tools 几万到十几万 RMB per engagement; consulting quoted at no more than 1万元. Boss is a hands-on practitioner; clients nationwide, concentrated in tier-1 cities. No effect numbers, team size, or delivery times were given — treat case-effect claims as marketing until independently shown.

## Screen observations (second read, 2026-11-11 — edges only; superseded by the full teardown further down)

A frame-extraction pass watched the video looped, reading what was visible around the still-undismissable login modal (centre third of frame blocked; screens are filmed tilted, so small text is largely illegible). Recorded as observed, NOT transcribed in full:
- **One shared design system across all five demos**: dark deep-blue/near-black base, cyan/teal accent colour, structure = list/navigation column on the left + main content area on the right.
- Cockpit （工作台）: radar chart (top-left), three trend lines (blue solid, teal solid, orange dashed, dip-then-rise), big money figure top-right (read as ¥88万； a smaller ~38.3万 below it — uncertain), KPI cards bottom-left (one read as ~1.62%, uncertain), donut chart bottom-centre labelled 1,174万， a teal-titled card bottom-right. I.e. a standard BI cockpit composition: KPI cards + radar + trend + donut, money metrics prominent.
- Scoring: phone showing WeChat-style chat list (third-party UI, not theirs) + tablet dark UI: semicircular gauge (yellow arc) on top, ~4 horizontal score bars with numbers at right.
- Content platform: left list (~7 rows, teal dots) with three teal pill buttons on top and a long blue button at the bottom; right = video-thumbnail grid (3 rows), small teal tags on thumbnails, a green "12" top-right (meaning unread).
- "Fashion sketch" segment screen: title bar contains "AI" and "CAD"; the drawing shown is a CAD-style wireframe of bottle-shaped objects with dimension lines — it does NOT look like garment sketches; mismatch between chapter label and visible screen is unresolved (possibly another client's CAD demo, or loose editing). Suspect numbers Φ170 / 8.5 unread with confidence.
- Xiaohongshu segment: two-column image-text grid alternating photos and document pages, one orange product-catalog-style page; cannot confirm whether it is the Xiaohongshu app or their own aggregation backend.
- **Not obtained**: exact nav/category labels, tab names, field names — the 文字分类 the user wanted. Route to completion: user screenshots the five demo moments in his Douyin app (timestamps 00:21, 01:14, 01:34, 01:57, 02:13) and sends them; then transcribe exactly.

## Screen teardown (full read, 2026-11-11 — user cleared the login wall)

The user cleared the Douyin login blocker (landscape remote access); a third pass paused at 00:28 / 00:40 / 01:15 / 01:35 / 01:45 / 01:58 / 02:13 / 02:21 and read the screens. Items marked 疑似 remain low-confidence reads (tilted filming, source resolution); everything else was actually read on screen.

**Design system (self-built screens)**: deep-blue near-black base, cyan/teal primary accent, orange as secondary data colour; chart vocabulary = ring gauge, radar, 3-line trend, horizontal score bars, column charts. The ONE exception is the HR workbench, which is a light (white) UI. Text taxonomy appears in three patterns: numbered hierarchy, region+project series, scoring dimensions+grade.

**Screen 1a — 驾驶舱 (00:28).** Title 「企业数据智能决策驾驶舱」, English subhead "DECISION COMMAND CENTER · REAL-TIME". Ring gauge 86.5%. Top metric row: 总销售额 ¥3,368万 / 净利润 ¥1,167万 （疑似 label) / 总成本 ¥2,201万 （疑似 label) / 人力资源 ¥88万. Trend chart caption includes 「收入/支出/利润…（共12项）」. Donut centre ¥1,174万 (segment labels unread). Radar chart left, orange/blue bar list lower-right. Subtitles: all data on one screen; the boss just watches this console.

**Screen 1b — HR 工作台 (00:40, light UI).** System name 「彩程团·人力资源」/「人力资源管理系统 v1.0」, page title 「概览」, 在职员工 1,286, chart 「近 6 个月入职离职」 (green 入职 / orange 离职 bars, values ~34/18, 41/18 疑似）, a green line 「已回复 12 个问题」 (an AI Q&A counter). LEFT NAV TAXONOMY (numbered hierarchy; items 疑似 where noted): 一、组织人事 — 1.1 组织架构管理， 1.2 人事档案管理， 1.3 员工入职合同； 二、薪酬管理 — 2.1 在职员工发放， 2.2 离职交接 Offer; 三、考勤管理 — 3.1 考勤月报， 3.2 薪酬核算发放， 3.3 社保公积金； 四、绩效管理 — 4.1 考核结果反馈， 4.2 绩效与人才盘点； 五、员工关怀 — 5.1/5.2 unread. (As read, 3.2 薪酬核算发放 sits under 考勤管理 — possibly a misread or their real grouping.)

**Screen 2 — 评分系统 (01:15).** Screen title is 「家装客户智能分析系统」 (the chapter calls it 地产客户 — label/screen mismatch). Right panel 「AI 实时评分」: gauge 92, labelled 综合评分. FIVE scoring dimensions （文字分类 core): 购房意向 / 预算匹配 / 决策周期 / 互动频次 / 价格敏感度 （末项疑似）, each a blue bar (per-dimension values unread). 「AI 解析标签」 area with two green tags (one 疑似「微信头像」). 「近期客户分级」: green grade A + 李女士. Left: phone with WeChat chat as evidence (contact 疑似 陈晓桦）.

**Screen 3 — 内容聚合平台 (01:35/01:45).** Title 「地产客 AI 内容聚合平台」. Left section 「1 素材创作」; green REGION TAGS pairing Shenzhen districts: 南山、福田 / 罗湖、龙岗 / 福田、龙华 / 光明、坪山 / 龙岗、盐田 / 大鹏新区. Bottom blue gradient button 「一键生成发布」. Right counters "12" and "~18h". Close-up cards are a property series: 深圳·天玺湾 1 / 深圳·天玺湾 2 / 深圳·天玺湖 3 (as read) / 深圳·天玺湾 4/5, with green 已发布-style tags （疑似） and a 10:24 duration — i.e. content is organised by district × property project.

**Screen 4 — AI CAD (01:58).** Title 「AI CAD 生成·服装草图…」, subhead AI 辅助设计； blue bar 「AI 生成五视图 CAD」. Drawing sheet footer fields: 图号 (read as PG-2026-041, 疑似） and 比例； dimensions 疑似 Φ27.0 and 8.5. The drawings are five-view wireframes of bottle-shaped objects — the mismatch with the 服装草图 label remains unresolved on-screen.

**Screen 5 — 小红书获客 (02:13/02:21).** NO custom backend UI: the segment shows third-party apps. A Xiaohongshu profile (outdoor-power influencer, ~18.6w followers, tabs 笔记/收藏/赞过， camping/outdoor notes grid), then a WeChat group 「销售后台·爆点电池组」 receiving a file 「客户线索包_20261029.zip」. The deliverable form is a workflow: replicate viral posts → aggregate → leads packaged as a zip → handed to the sales team over WeChat. Client niche visible here: 户外电源 (outdoor power stations).

## The common FDE chassis (what all five cases are built from)

1. **An LLM API** (GPT/Claude-class or domestic 豆包/通义/DeepSeek) — the reasoning/text core.
2. **A workflow/agent orchestration layer** — low-code (Dify, Coze/扣子， n8n, FastGPT) for speed, or code (LangGraph etc.) when the logic outgrows drag-and-drop. This is where "the chain" lives.
3. **Data integration** — official APIs/webhooks first （企业微信/飞书/钉钉/CRM); systems without APIs are reached by RPA （影刀/UiPath class) or browser automation, which is slower and more fragile.
4. **Structured output discipline** — the LLM returns JSON against a schema (scores, fields, tags), never free text, wherever a downstream system must consume it.
5. **A thin front end** — a dashboard/workbench page （驾驶舱） or a bot inside the client's existing chat tool; the client never sees the plumbing.
6. **Deployment + iteration on the client's data** — cloud or client-side hosting, logging, cost caps, and fast revision cycles after go-live. The FDE fee buys the iteration, not just the first version.

## Case blueprints (Muse's reconstruction — standard practice, not video disclosure)

**Case 2 — 地产 AI 实时评分 (simplest; pure data + LLM).** Ingest chat records from 企业微信/CRM (API or scheduled export) → webhook/queue on new conversation → LLM scores against a rubric the sales team agrees on (intent signals, budget, urgency, completeness of contact info) → JSON score + reason written back to the lead record → hot leads pushed to sales reps with an alert. Value: reps stop reading every chat; follow-up priority becomes data.

**Case 3 — 内容聚合平台 (pipeline orchestration).** Trend/source aggregation (RSS, platform hot-lists, competitor monitoring) → LLM generates platform-specific copy → visuals from templates/AI image generation (the chapter's "拍摄" most plausibly means produced visuals, not physical filming — inference) → programmatic editing (ffmpeg/template engines, 剪映-style draft automation) → scheduled multi-platform publishing (official APIs where they exist; automation where they don't, with account-risk caveats) → performance data flows back to选题. Value: a content team of one behaves like five.

**Case 1 — 超级智能体工作台 (RAG + multi-agent + dashboard).** Several specialised agents behind one entry: HR knowledge Q&A (RAG over policies/handbooks), résumé screening (parse → rubric score), approvals/forms via the client's OA APIs （飞书/钉钉）, plus a cockpit page that aggregates live metrics from the connected systems. "一键操作、无需HR" is the marketing compression of "routine HR queries and paperwork no longer need a human relay". Hardest parts are permissions, data plumbing and keeping the knowledge base current — not the chat UI.

**Case 4 — 服装 AI 草图 (image models + style control).** Text/reference → batch sketch generation using an image model with style control (LoRA fine-tune on the brand's past designs, or ControlNet-style sketch conditioning) → designer picks and refines by hand. The AI replaces the blank-page hours, not the designer's judgement. Implementation is mostly an image-model API + a dead-simple internal web UI + a feedback loop that keeps improving the style set.

**Case 5 — 小红书获客 (hardest; platform-risk-bound).** Monitor viral posts in the client's niche → extract their structure (hook, title pattern, topic) → LLM remixes into the client's voice → drafting/scheduling (semi-automated where the platform forbids full automation) → comments/DMs harvested into a lead table/CRM. Honest caveat: scraping and auto-posting sit against platform ToS; production FDE versions lean on official creator/enterprise tools plus human-in-the-loop publishing. Anyone selling "fully automatic, zero risk" here is overselling.

## The FDE method (the transferable part)

1. **Discovery on-site**: interview the people who do the work, not only the boss; shadow the actual process; get real sample data.
2. **Chain mapping**: draw the end-to-end chain （获客→跟进→成交→交付→复购 or the client's equivalent) and mark where hours and errors concentrate.
3. **Pick ONE high-ROI bottleneck** for the first build — the one with measurable before/after (hours saved, leads answered, error rate). Resist rebuilding everything.
4. **Build thin, on real data**: smallest working version wired into the tools the client already uses (chat app, CRM, spreadsheets) within days, not a platform migration.
5. **Iterate in production**: the first version is a probe; budget half the engagement for revision after staff actually use it.
6. **Productise the pattern**: each engagement should leave behind a reusable template (the second real-estate scorer costs a tenth of the first) — this is how a one-person FDE shop scales.

## Industry verticality — the UI is the proof (the user's career lens, stated 2026-11-11)

The user is learning FDE because he may switch careers into it — doing AI upgrades for enterprises — and his core insight is that **what an FDE shop really sells is industry verticality （行业垂直度）**: not generic AI tooling, but a system whose every visible surface speaks the client's own trade. The UI is where verticality becomes visible and where the boss decides whether the system feels "made for us". Rules distilled from the teardown, to apply to any future FDE work:

- **Boss screen first （驾驶舱）**: money metrics on top (sales / profit / cost, in the client's own accounting words), everything on ONE screen, zero technical jargon. Its job is trust, a feeling of control, and renewal — the dark "command center" styling is a sales surface, not decoration.
- **Operator screens mirror the client's real taxonomy**: the HR workbench copies the company's own management hierarchy as a numbered outline; the content platform organises by district × property project; the scorer's five dimensions are pure sales-floor vocabulary. Never impose a generic SaaS category tree on a vertical client.
- **Light vs dark follows the job, not fashion**: long-hours daily operations (HR) get a light UI; the executive cockpit and demos get the dark showcase treatment.
- **Deliver inside existing habits**: the lead-gen deliverable lands as a zip file in the sales team's WeChat group. "老板用得舒心" largely means *nobody had to learn a new tool or change where they already look*.
- **Accumulate vertical packs, not one-off projects**: for each industry keep a reusable pack — chain map, cockpit metric set, nav taxonomy, scoring dimensions, delivery form. Depth in one vertical compounds (the second client in the same industry is mostly configuration); breadth across many industries without depth is just custom labour. Career implication: pick one or two verticals first and go deep.

## Beginner roadmap (for a non-coder learning to deliver this, AI-pairing throughout)

- **Stage 0 — FDE thinking (weeks 1–2)**: chain mapping, ROI spotting, interviewing users. A business-minded beginner's edge is here, not in syntax.
- **Stage 1 — Low-code workflows (weeks 2–5)**: Dify or Coze + n8n; learn what an API, a webhook and JSON actually are by wiring them. Milestone: replicate Case 2 (lead scoring) with spreadsheet input.
- **Stage 2 — Python with an AI pair (months 2–3)**: read and modify code an AI writes for you; HTTP requests, files/tables, schedulers. Milestone: the scorer now pulls data automatically and pushes alerts.
- **Stage 3 — LLM application patterns (months 3–4)**: prompt design, structured JSON output, function/tool calling, RAG knowledge bases. Milestone: replicate Case 1's HR Q&A core, then Case 3's copy pipeline.
- **Stage 4 — Media generation (month 4–5)**: image models + style control (Case 4); programmatic video editing (Case 3's back half).
- **Stage 5 — Delivery engineering (month 5–6)**: deployment (Docker/cloud), logging, API-cost control, acceptance testing with the client, turning one build into a template. Milestone: one complete, paid-grade engagement end-to-end (Case 5 last — it carries platform-ToS risk and needs the human-in-the-loop design judgement of the earlier stages).
- Realistic pace (estimate, part-time): 3–6 months to a first deliverable a small business would pay for; the binding constraint is discovery/acceptance skill, not coding speed, especially when AI agents do the typing.

## Industry packs （行业技能包） — the deep-vertical programme (started 2026-11-11)

The generic chassis above only gets ~30% of a client's expectations. The user's main programme: deep-dive individual industries until a per-industry pack pre-answers ~90%+ of what that industry's boss expects (data, dashboard, taxonomy), leaving only micro-adjustment. Each industry is a standalone, exportable skill — designed to be imported into an agent installed on the client's machine, which then deploys the stack, helps enter the initial data, and shows results.

**Pack standard — every industry pack contains nine parts:** (1) industry snapshot & buyer profile; (2) full business chain map, acquisition → after-sales/repeat; (3) data dictionary — core entities with field-level detail (name/type/source/required), used verbatim to build tables and the data-entry forms; (4) boss dashboard spec — metrics with calculation definitions, refresh cadence, layout zones, alert thresholds; (5) workbench taxonomy — navigation in the client's own management language, with per-module function lists; (6) AI insertion points — per chain step: LLM/RPA/OCR task, input→output, human-review gate; (7) scoring & grading system in that industry's own vocabulary; (8) deployment import checklist — ordered deploy steps for the receiving agent + the initial data the client must supply + the minimum dataset to show effect; (9) compliance red lines & expected micro-adjustment points.

**Packs (status):**
- 法律·投流型律所 → `fde-pack-legal` (user-specified; flagship chain: 投流→接入→案情录入→AI诉状→办案→跟踪→交付→售后）
- 知识付费 → `fde-pack-knowledge` (user-specified)
- 电商 → `fde-pack-ecommerce` (user-specified)
- 医美/口腔 → `fde-pack-medbeauty` (Muse-selected: paid-traffic high-ticket, consultant-closing chain isomorphic to law firms)
- 家装 → `fde-pack-renovation` (Muse-selected: demand already verified in the FDE video; high ticket, long chain, milestone payments)
- 连锁门店 → `fde-pack-chain-stores` (Muse-selected: multi-store dashboards & HQ supervision are hard recurring needs)

Cross-cutting foundation for every pack's knowledge layer (client document KB + customer memory): `agent_memory_kb_architecture` — memory taxonomy, write/conflict policy, hybrid retrieval, document-KB engineering chain (parsing, structure-aware chunking, version effective-date governance, gold-set evaluation), and the GitHub project map (Mem0 / Graphiti / Letta / Cognee).

Career/positioning layer above this playbook: `fde_elite_engineer` — the Dual-Carrier Battle Group （双航母战斗群） system: a data platform (ammunition factory) + an evaluation platform (seven dimensions, gold-set regression gates, bad-case回流） as the two carriers, business Agents as the fleet, Harness/AI Infra/SDD as escorts; project four-condition check （有业务/有体系/可落地/有闭环）, role positioning with an evidence pack (never fabricated history), and the L0–L4 capability ladder. This playbook covers how to deliver for one client; that skill covers how an FDE grows and wins with a system.

## Limits

- The video is a 3:50 marketing visit piece: no tools, no architecture, no effect data disclosed; Douyin's chapter summary is itself an AI digest of the audio, one level removed from the boss's words.
- Blueprints here are the industry-standard way such systems are built in 2026; a specific shop may differ (e.g. all-扣子， or all-custom-code).
- Pricing （几万到十几万/咨询≤1万） is one Shenzhen shop's chapter-summary figure, not a market survey.
