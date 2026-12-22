# SMC Quant Signals — 聪明钱结构指标与量化验证方法

Source (collected 2026-11-10 at 大古老师's request, learning-inbox item 8): X post by 爱吃折耳根的Ace (@_zheergen), 2026-11-09 — https://x.com/_zheergen/status/2119667965691826435 , introducing the open-source Python library **Smart Money Concepts** (github.com/joshyattridge/smart-money-concepts, MIT, ~2.2k stars, `pip install smartmoneyconcepts`), plus the author's quoted post on **AlphaSift** (github.com/ZhuLinsen/alphasift, Apache-2.0), an AI stock-screening engine. Both repos were opened and verified read-only on 2026-11-10. The indicator definitions below are the standard ICT/SMC concepts written out as computation rules in our own words (the concepts are public trading knowledge; no upstream code is copied).

**What this skill is:** the method card for turning ICT/SMC chart concepts — usually drawn by feel — into computable, countable, backtestable data, and for judging any signal/strategy by verified forward performance instead of by how good the chart looks. It backs the user's trading data-table Space and any future SMC work by the GrokBot trading desk.

## The core idea

SMC concepts are only useful when they are *statistics*, not drawings. Every concept below is defined as a deterministic function of OHLC(V) bars, so it can be computed identically on XAUUSD, crypto, US stocks and A-shares, scanned in bulk, and fed into a backtest. The source video's own verdict is the rule: its BTC hourly test (2 years, ~17k bars) reported ~97.9% of FVGs eventually fully filled and ~84% of liquidity pools eventually swept — treat those exact numbers as the video author's unverified claims, but adopt the *practice*: measure the fill/sweep/base rates on your own data before trading a concept.

## The eight structure functions (computation rules)

Input: bars with lowercase `open, high, low, close` (+ `volume` where noted). All functions return per-bar series aligned to the input.

1. **Swing highs/lows** — `swing_length = N` (default 50 in the library; 5–15 is saner intraday): a bar is a swing high if its high is the maximum of the N bars on both sides; mirror for lows. **Confirmation lag is N bars** — see the repainting warning below; everything else builds on swings.
2. **FVG (Fair Value Gap)** — bullish: bar[i].low > bar[i-2].high, gap zone = [bar[i-2].high, bar[i].low]; bearish mirrored. Track each gap's **mitigation index** (first later bar that trades back into/through the zone). `join_consecutive` merges adjacent same-direction gaps.
3. **BOS / CHoCH** — using confirmed swings: a close breaking the most recent swing high/low continues the current structure direction = **BOS**; a close breaking against the prevailing direction (first opposite break) = **CHoCH** (trend-change signal). Return the broken level and the bar index of the break.
4. **Order Blocks (OB)** — the last opposite-colour candle before a BOS/CHoCH displacement move; zone = that candle's full high–low range, with its volume and a strength percentage. A zone dies when price closes through it (close mitigation) or, in the softer variant, wicks through.
5. **Liquidity pools** — clusters of near-equal swing highs (or lows) within `range_percent` (default 1%) of each other. Record the level, where the cluster ends, and whether/when it was later **swept** (price trades beyond the level, typically by a wick, then rejects).
6. **Previous high/low** — prior period's high/low for 15m/1H/4H/1D/1W/1M frames, with flags for when the current bar breaks them. The multi-timeframe key levels.
7. **Sessions** — Sydney/Tokyo(Asia)/London/New York (+ kill zones): for each bar, whether the session is active and the session's running high/low. Gold and FX-style strategies live and die by session ranges.
8. **Retracements** — from the latest confirmed swing leg: current retracement % and deepest retracement % of the leg, with direction.

## Repainting warning (the one that ruins backtests)

A swing at bar *i* is only *knowable* at bar *i+N*. Any backtest that lets a strategy "see" a swing, OB or CHoCH before its confirmation bar is trading on future data and its results are fiction. Rules: (1) in backtests, shift every swing-derived signal by its confirmation lag; (2) in live display, mark unconfirmed (still-forming) swings/zones visually distinct from confirmed ones; (3) when a vendor or video shows spectacular SMC backtest numbers without stating the confirmation handling, assume lookahead until proven otherwise.

## Signal composition (how the pieces become a decision)

Score in layers, never from one concept alone:

- **Structure bias**: last BOS/CHoCH direction + price position vs previous day/week high-low.
- **Location**: is price at/near a live OB or unmitigated FVG (entry zone), or in no-man's land (no trade)?
- **Trigger**: liquidity sweep of a pool followed by rejection, or a lower-timeframe CHoCH inside the zone.
- **Classic-indicator agreement**: EMA stack (8/21/50/200), MACD, RSI(14), ADX trend strength, ATR for stop distance and volatility regime — SMC gives the *where*, classic indicators sanity-check the *whether*.
- Output is always a full ticket: direction, strength score, entry zone, stop (beyond the structure level, ATR-checked), targets (next liquidity pool / previous high-low), and the reason string naming which layers fired.

## Backtest discipline (non-negotiable)

- Costs in, always: per-market spread + slippage presets (XAUUSD wider than BTC, A-shares include stamp duty on sells if modelled) — a strategy that only works at zero cost does not work.
- Minimum evidence: ≥30 trades, and report win rate, profit factor, max drawdown, Sharpe, average R — not just total return.
- Split in-sample / out-of-sample (e.g. 70/30) and show both; a big gap between them is curve-fitting, say so.
- Full trade list exportable; equity curve drawn against buy-and-hold of the same series.
- The source repo's own disclaimer stands: educational tooling, never a sole basis for trading decisions.

## The AlphaSift pattern (from the quoted post) — screening + T+N verification

For stock selection across a universe (A-shares 5,000+, also US/HK/JP): hard factor filter first (valuation/volume/momentum conditions as data, not vibes) → factor scoring → optional LLM re-ranking of the short list only → **sector cap** (max names per industry, so one hot sector can't fill the list) → save every pick with its date and conditions → **revisit at T+5 / T+10 / T+20 trading days** and score return, win rate and excess return vs the benchmark (e.g. CSI 300). The revisit step is the whole point — most screening looks smart because nobody comes back to check. Apply the same T+N log to *signals* from the SMC engine: snapshot the signal, then let the calendar grade it. Watch the known traps raised in the post's own replies: survivorship bias and suspended stocks in A-share universes.

## Balance note

SMC has vocal skeptics (a top reply on the source post: FVGs and order blocks are "modern pivot points with a fancy name"). The honest position: these are price-structure *descriptions*, and whether any of them carries edge on a given market/timeframe is an empirical question — which is precisely why this skill insists on base rates, confirmation-lag honesty and out-of-sample checks before any concept is promoted into a strategy.
