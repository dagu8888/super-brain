# Agent Visualization Design — 节点图式 Agent 平台可视化设计参考

Source (collected 2026-11-10 at 大古老师's request, learning-inbox item 7): Douyin video by PixVision, 2026-09-28, 《Agent网页AIGC创意设计案例分享》 — https://v.douyin.com/tInWZRJHUHY/ (video 7690545900364835705, 21 seconds). Read in full via browser on 2026-11-10; limitations are listed at the end of this file and apply to everything above them.

**What this skill is:** a distilled design-pattern card extracted from the single case shown in that video — a dark, node-graph data platform ("Central AI Policy Platform", a policy/law intelligence UI, NOT an agent-team UI). It captures (1) the visual system, (2) the visualization logic, and (3) how both translate to a multi-agent organisation view (e.g. a future Super-Brain console). It is a style/logic reference only: no content, data or wording from the case is to be reused, and the case's production method is unknown (see Limits).

## The case in one paragraph

A near-black deep-green canvas. At the centre, one glowing gold sphere (the constitution/core). Thick gold beams radiate to a ring of large pink domain nodes; thin cyan/white lines connect many small colour-coded nodes around them. A vertical timeline rail (2016–2024) sits left, a legend bottom-left, live-counting KPI numbers bottom-right, and a persistent bottom bar holds a question input plus agent entry chips. The camera flies: full overview → zoom into one node → a fan of arcs expands its relations → a glass detail card slides in from the right. That zoom path is the product's core interaction.

## Visual system (distilled)

- **Base:** dark mode, near-black desaturated green/ink background; the background is a void, all light comes from the data itself.
- **Colour semantics (one colour = one class, kept consistent everywhere including the legend):**
  - Gold = the core / highest authority + selection state (centre node, main beams, selected card outline).
  - Pink/magenta = second-tier domain entities (large nodes).
  - Purple = document/rule objects (medium glowing spheres).
  - Cyan-blue = secondary connections, auxiliary light.
  - Mint/teal = service-type small nodes; pale gold/white = minor objects.
- **Hierarchy is encoded three ways at once:** node size, brightness/glow intensity, and typeface size. The most important thing on screen is literally the brightest.
- **Edges have weight semantics:** thick glowing beams = primary/strong relations; thin lines = secondary relations. Never draw all edges equal.
- **Surfaces:** glassmorphism detail cards — translucent dark fill, soft light border, large radius — floating over the graph, never replacing it.
- **Numerals as spectacle:** headline stats count up live in a corner; big numbers get the largest type on screen.
- **Motion:** continuous slow camera flight (dolly/zoom) between levels, arcs that grow and retract with travelling light points, a brief 3D tilt transition between scenes. Motion carries the navigation; there are almost no hard cuts.

## Visualization logic (the reusable part)

1. **Radial single-centre graph.** One centre node, tiers radiating outward. A viewer grasps "who is on top, who belongs to whom" in under two seconds.
2. **Drill-down path 总→分→细 (overview → node → relations → detail):**
   - Level 0: whole graph + legend + timeline + headline stats.
   - Level 1: zoom to one node; the rest dims.
   - Level 2: the node fans out arcs to grouped relation counts (e.g. "18 Services / 3 Entities / 24 Related Laws / 32 KPIs") — counts first, names second.
   - Level 3: a glass detail card (status tag, freshness date, sentiment metric with delta, a 2×2 stat grid, an AI-analysis block, one action button).
3. **Status is shown as data, not icons.** Each object carries a gap counter ("GAPS 12"), red/green micro-bars, an Active tag, a sentiment percentage with month delta and a qualitative grade. Absence/problems are quantified, not coloured vaguely.
4. **Time is a rail, not a filter menu.** A vertical year axis with the current year capsule-highlighted; the highlight appears to advance with playback.
5. **The agent is a dock, not a character.** No avatars, no chat org-chart. The agent layer is a persistent bottom bar: question input + "My agent +N" chip + an "AI Analysis" action; analysis results appear as structured blocks inside detail cards and as a popover over the graph (critical concerns / proposals), i.e. the agent speaks through the data surface, not through a mascot.
6. **Every view keeps its anchors:** legend, stats corner and agent dock stay put across zoom levels, so the user never loses orientation while flying.

## Translating it to a multi-agent organisation view

For a Super-Brain-style console (when visualisation is authorised — it is the LAST build phase, not now):

- Centre gold node = the user + chief layer; thick gold beams = direct command lines to department/agent leads; thin lines = task handoffs between workers.
- Node colour by role class (chiefs / builders / operators / external bots), size+glow by current load or importance.
- Replace "GAPS n" with an exceptions counter per agent (dead tasks, unclaimed, stale heartbeat) — problems quantified per node, exactly like the case.
- Timeline rail = task/event history; selecting a node fans out its current tasks as grouped counts before names.
- Detail card per agent: status tag (proven states only — never let a heartbeat pose as execution), last-verified timestamp, 2×2 stats (claimed / done / failed / dead), and an analysis block written by the chief.
- Keep the agent dock: one input ("ask / dispatch") + chief's analysis action, persistent across all levels.

## Hard rules when applying this style

- One colour system per product; colour must mean something and the legend must say what.
- Glow is a budget: reserve the strongest glow for the single most important element per view.
- Do not fake liveness: counting numbers, advancing timelines and flowing edges must be driven by real data or omitted — decorative fake motion on a control console destroys trust.
- Mobile first: this case is a desktop spectacle; on a phone the graph must degrade to the drill-down list (centre → tier list → detail card) with the same colour semantics.

## Limits of this source (read before citing it)

- The video is 21 seconds and shows exactly ONE case, despite the plural-sounding title; it is a policy-data platform, not an agent-team product — the agent-visualization transfer above is Muse's inference, not something the video demonstrates.
- No production method is disclosed anywhere: no tool names in the video, description or readable comments (commenters openly ask "what software / any source code / any URL" and get no answer). Treat any claim about how it was made as unknown.
- Audio could not be transcribed (no audible track/subtitles in the web player); fine print in fast frames is partly truncated — node labels quoted in working notes are best-effort reads, not verified text.
- Engagement at read time: 653 likes / 584 saves — a saved-for-reference piece, not a viral one; its authority is the design work itself, nothing more.
