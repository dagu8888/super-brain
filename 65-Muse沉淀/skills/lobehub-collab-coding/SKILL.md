# LobeHub Collab Coding — 多 Agent 协作解决代码任务（LobeHub 机制蒸馏）

Source (studied 2026-11-10 at 大古老师's request, learning-inbox item 9): LobeHub on GitHub — repo **lobehub/lobehub** (renamed from lobehub/lobe-chat in 2026; ~83.7k stars at 2026-11; **LobeHub Community License**, Apache-2.0-based with commercial-derivative restrictions — read the licence before any commercial reuse of the product itself). Primary material read first-hand: the official Agent Groups docs (lobehub.com/docs/usage/agent/agent-team), the official Coding Agents integration page (lobehub.com/zh/coding), the repo README/docs index, and server source snippets surfaced in search. This skill distils LobeHub's *collaboration mechanisms* into a playbook for our own agent legion; no LobeHub code or doc text is copied, and nothing here requires installing LobeHub.

**What this skill is:** how to organise several agents to solve a code task together the way LobeHub does — an orchestrator that routes *tasks* (not prompts) to a roster of specialists, four collaboration modes, a shared task board + shared context, evidence-based delivery, and a human acceptance gate. Mapped at the end onto Super-Brain (Muse = orchestrator, Trae/DSH/Claude/Codex/GrokBot = roster, gateway ledger = board, GitHub brain repo = shared memory).

## The LobeHub model in one paragraph

Agents are the unit of work. A group has one built-in **Orchestrator** whose whole job is: understand the goal, assign work to the right members, coordinate the order of contributions, summarise and extract conclusions, keep the work on-topic. Members are specialists with explicit roles; external coding agents (Claude Code, Codex, also OpenClaw/Hermes) join the same roster and share **one task board, one history, one permission system** — the platform supplies routing, permissions, logs and shared memory, while each coding agent keeps its own subscription/keys and does the repo work itself. Work is handed over as a **task**: the coding agent plans the change, edits files, runs the tests, iterates until they pass, and opens a PR; the **diff, logs, test runs and PR link land in the task's history timeline**, where a human (or the orchestrator) can approve, send back, re-run, or hand the task to another agent. The PR merges only after acceptance.

## The four collaboration modes (pick per code task)

1. **Sequential （顺序）** — members work one after another in a fixed order with explicit handoff artifacts. LobeHub's own software-team template: Requirements Agent (writes the PRD) → Technical Architect (designs architecture/spec) → Developer (implements + docs) → QA Tester (reviews code, proposes test cases, hunts edge cases). *Use for: feature development, any pipeline with clear handoff points.*
2. **Parallel （并行）** — members attack independent aspects simultaneously. *Use for: independent modules, multi-angle code review (correctness / security / performance in parallel), research spikes.* Only for subtasks that genuinely don't block each other.
3. **Iterative （迭代）** — two (or more) members loop: producer drafts → reviewer feeds back → producer revises → final review. *Use for: implementation↔review fix loops, doc/code polish, anything where quality comes from rounds.* Cap the rounds in advance or it never converges.
4. **Debate （辩论）** — advocate argues a position, critic attacks assumptions, analyst weighs evidence, mediator synthesises. *Use for: architecture decisions, technology selection, contested trade-offs — before committing build effort.* (This is the mode to run before a big design is handed to a builder.)

Above the group sits the **CAO pattern** (LobeHub's "Chief Agent Operator", 2026): the orchestrator reviews its own work, assembles sub-agents when needed, and **stops only when a human decision is genuinely required** — the human's job shrinks to accepting results and making calls, not relaying messages.

## The code-task delegation contract ("hand a task, not a prompt")

Every delegated code task carries, on one card:
- **Goal + repo context**: what outcome, which repo/branch, relevant files/docs the agent must read first.
- **Acceptance tests**: the exact test commands / checks that define "done" — the agent iterates against these, not against vibes.
- **Permission tier**: what it may do freely vs what needs approval. LobeHub's example split: opening PRs = free; deploying = human OK first. (Our version: builds/tests/PR drafts free; production changes, deletions, credential or exposure changes = the user's call.)
- **Evidence requirement**: delivery = diff + test output + PR/change link in the task timeline. No evidence, no "done".
- **Acceptance gate**: orchestrator/human reviews the evidence timeline → accept / send back with specific failed checks / re-run / hand off to a different agent. Merging (or deploying) happens only after acceptance.

## Role & team design rules (from LobeHub's own best practices)

- **Roles are contracts, not vibes.** ❌ "Agent 1: help with content." ✅ "Research Agent: find 3–5 credible sources, summarise key points, include statistics and quotes." For code: state inputs, outputs, and the exact artifact produced.
- **Specify the handoff artifact.** In sequential mode, define precisely what member N passes to N+1 (e.g. "Architect outputs a Markdown spec with interfaces and file list; Developer implements against it; QA tests against the spec's acceptance list").
- **No redundant roles.** Overlap = repeated work and conflicting edits. One driver per file/task at a time.
- **Right-size the team.** Start with 2–3 agents; add only when a bottleneck is proven. Bigger groups get slower, not better.
- **Match models to steps.** Strong reasoning models where judgement matters (architecture, review); faster/lighter models for mechanical steps (formatting, changelog drafts, test scaffolding).
- **Shared guidelines live in the group context.** One shared prompt/constitution for the group (rules, style, red lines) + per-role prompts on top — inconsistency between members usually traces to missing shared context.

## Implementation lessons (from LobeHub's server code, worth stealing)

- **Dispatch by ID, never by role name.** Their group runtime carries every member's real agent ID because role names don't resolve — dispatching to a name string fails silently ("member failed to start"). (Super-Brain already learned this the hard way: gateway registry validation, dispatch by registered identity.)
- **Steering messages are ephemeral.** The orchestrator's per-turn instruction to a member is injected without persisting it into the shared conversation, so coordination chatter doesn't pollute the team's shared history/context.
- **Group runs must scope history by group.** A supervisor starting with the wrong (empty) history loses everything derived from it — context assembly is per-group, explicit, and testable.
- **Self-improvement is a ledger, not a slogan.** Their product surfaces a per-agent practice log: what it got wrong becomes a recorded lesson; a rule it keeps breaking gets flagged for re-teaching. (Marketing-page accuracy percentages are unverified — copy the ledger idea, not the numbers.)

## Mapping onto Super-Brain (our legion, today)

- Muse （幕僚长） = Orchestrator/CAO seat: decomposes, assigns, supervises, accepts — already the appointed role.
- Roster: Trae (main builder, server ops), DSH一号/二号 (resident machine builders), Claude/Codex (cloud coding), GrokBot/MAUSBot (cloud/local operators + internal teams).
- The gateway task ledger = the shared task board; the GitHub brain repo = shared memory/Pages; writebacks = the evidence timeline.
- What LobeHub's model says we still lack (matches our own 2.0 audit): a formal **acceptance/rework step** on every task (theirs: approve / send-back / re-run / hand-off), **evidence-first delivery** as a hard rule, and **permission tiers written on the task card** rather than negotiated per incident.
- Default pipelines to reuse: feature build = Sequential (requirements→architect→developer→QA); code review = Parallel multi-angle + Iterative fix loop; architecture choice = Debate first, then Sequential.

## Limits

- LobeHub is a *product* (a workspace/orchestration layer), not a coding engine — the code quality comes from the coding agents it routes to. Its group modes are conversation-level orchestration; long-running unattended execution, retries and dead-letter handling are not its documented strength — our gateway still needs its own reliability layer.
- Product claims from its marketing pages (self-evolving accuracy, marketplace sizes in the hundreds of thousands) are vendor claims, unverified here.
- Group-chat orchestration burns tokens fast (every member sees the discussion); for pure machine-to-machine task chains, a ledger/queue (our gateway) is cheaper than a group chat. Use group modes where human-visible deliberation is the point; use the queue where it isn't.
