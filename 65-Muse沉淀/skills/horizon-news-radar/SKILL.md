# Horizon 新闻雷达 — 自建 AI 信息筛选与每日简报

Source (studied 2026-11-11 at 大古老师's request, learning-inbox item 12): X recommendation post by Gk (@0xGky, ~1.5万 followers), published 2026-11-10, pointing to the open-source project **Horizon** — github.com/Thysrael/Horizon (repo verified at study time: 13.5k stars, 1.9k forks, 352 commits, 47 contributors, Python 99.7%, **MIT licence**, no formal Release yet, actively maintained — latest commit within the last day; the post's "13K stars" claim checks out). Live demo site: horizon1123.top. **What this skill is:** the distilled operating model of Horizon — a self-hosted AI news radar that turns many noisy sources into one scored, deduplicated, bilingual daily brief — plus how we would run it. Nothing is installed yet; the quality caveats are in Limits.

## The pipeline (the transferable model)

1. **Aggregate** — pull the last N hours (default `--hours 24`) from many sources into one pool.
2. **Route & score by Profile** — each item is matched to a *Profile* (a reusable editorial rule-set: what belongs in this class, what is worth keeping, how it should be written) and AI-scored; items below the Profile's threshold are dropped (example config: `tech-news` threshold 7.0).
3. **Deduplicate by topic** — same-story items from different sources merge (`topic_dedup: true`).
4. **Enrich** — surviving items get web background research and top community discussion attached.
5. **Balance the digest** — per-category caps stop one hot topic from flooding the brief (example: max 20 items total; AI group ≤5, finance ≤5, other ≤3; caps apply after filtering, before enrichment).
6. **Write & deliver** — a Markdown brief in Chinese and English, delivered via GitHub Pages daily site, email subscription (SMTP/IMAP handles subscribe/unsubscribe), webhooks (Feishu/Lark, DingTalk, Slack, Discord, custom), or WeChat notification (via iLink Bot scan-login; WeChat reply limits apply).

## Sources it can drink from

RSS/Atom feeds · Hacker News (top stories by score, with top comments) · Reddit (subreddits and user posts, with top comments) · Telegram (public channels) · X/Twitter (user timelines and keyword search, **via Apify** — a third-party service, expect its own cost/limits — with top replies) · GitHub (user activity and repo releases) · OpenBB (finance/company news by watchlist) · OSS Insight (trending repos) · GDELT · Google News (via RSS).

## Profiles — the editorial brain

Built-in examples: `tech-news` (event + background, impact and community discussion when relevant), `tech-blog` (engineering deep-dives: background, solution, practical takeaway), `ai-creator` (creator material: summary, plus timeliness hook and content angle when relevant). A source can be pinned to a Profile, set to `auto` (AI matches), or restricted to a list (e.g. `["tech-news", "finance-news"]`). Custom Profiles are the main customisation surface: they encode *your* definition of "worth reading" — this is the part worth copying even if we never run Horizon itself.

## Running it (from the repo README)

- Install: `uv sync` (or `pip install -e .`; OpenBB extra: `uv sync --extra openbb`); Docker also supported (`docker compose run --rm horizon`).
- Configure: interactive wizard `uv run horizon-wizard` generates `data/config.json` from stated interests (e.g. "LLM inference", "web security"); or hand-copy `.env.example` + `data/config.example.json`. **Keys live only in `.env`; config files reference env-var names** (e.g. `api_key_env: OPENAI_API_KEY`) — matches our credential discipline.
- AI providers: Claude, GPT, Gemini, DeepSeek, Doubao, MiniMax, OpenRouter, Ollama (local = zero API cost); eligible ChatGPT subscribers can use the `openai-chatgpt` provider via "Sign in with ChatGPT" OAuth instead of an API key.
- Run: `uv run horizon` → briefs land in `data/summaries/`. Also exposes an **MCP server** so an AI assistant can drive the stages separately, and ships an Agent Skill (`npx skills add Thysrael/Horizon --skill horizon -g`, needs Node 22.20+).

## Fit for Super-Brain (why this was worth learning)

- It is a ready-made **情报雷达** for the user's standing interests (X/TG/RSS/HN/GitHub in one scored feed): the learning inbox and the "scout quality frontier tech" role both run on exactly this — scored, deduplicated, background-enriched items instead of raw feeds.
- Scoring + dedup + category caps **save LLM quota** versus polling raw streams (compare: the GrokBot 5-second polling lesson). The radar reads on a daily cadence, not in real time.
- Bilingual Markdown briefs delivered to WeChat/webhook fit phone-first reading; the GitHub Pages route makes a permanent daily archive.
- If deployed later: candidates are the free-LLM gateway (DeepSeek/Doubao-class models for scoring keep cost near zero) and a modest source list to start (RSS + HN + GitHub + Telegram public channels; add the Apify-backed X source only with eyes open about cost).

## Limits

- **No quality benchmarks exist** — neither the post nor the README quantifies filtering accuracy, dedup quality or brief quality; "真正值得一看" is the recommender's subjective claim. Star count (verified) measures popularity, not output quality.
- Trendshift/HelloGitHub honour badges are displayed by the project itself; not independently verified in this study.
- The README carries sponsor advertising (API-relay discount offers) — marketing, unrelated to the software; ignore for evaluation.
- X/Twitter ingestion depends on Apify (third party, paid tiers, platform-ToS exposure sits with that route); Telegram is public channels only.
- Pre-1.0 project (no formal Release, no PyPI yet): pin a commit if deployed.
