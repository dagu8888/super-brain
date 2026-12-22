# US Number Keepalive — 美国手机号低成本保号参考（RedPocket 为主）

Source (collected 2026-11-09 at 古大's request, learning-inbox item 5): X Article by Asa (@app_sail), 2026-03-27, “美国手机号 RedPocket 办理激活续费全流程” — https://x.com/app_sail/status/2037437653071835440 . The author is an AI builder writing a series on opening/keeping US-service accounts (the article is one part of his Claude-account series; the follow-on piece he links is a Claude Code anti-ban guide built on a full US setup: US VPS + US number + US-region accounts).

**What this skill is:** a distilled reference card for “I need a long-lived US phone number, mainly to receive verification SMS while in China, at the lowest keepalive cost”. Prices and plan facts below are **time-stamped claims, not guarantees** — the article's figures are from 2026-03, independently re-checked against a third-party guide updated 2026-10 (site2us). Re-verify price, term and roaming rules on the official listing on the day of any purchase.

## The short answer

As of the checks above, the cheapest credible keepalive route is **RedPocket Mobile's eBay-only annual plan: about $30 per 360 days** (≈$2.50/month), on AT&T (RedPocket calls it GSMA), with US unlimited talk/text + 200MB data per 30 days, as a physical SIM or eSIM. RedPocket is a US MVNO reselling the big-three networks. The number's job is receiving verification codes (Claude, PayPal, Google, TikTok, Apple ID, banks); it is not a data plan.

## Options compared (author's table, 2026-03, cross-checked where noted)

| Option | Cost (claimed) | Form / network | Status |
|---|---|---|---|
| **RedPocket (eBay annual)** | ~$30 / 360 days | SIM or eSIM · AT&T (GSMA) | Cheapest found; eBay-only price, changes often |
| Ultra PayGo “紫卡” | ~$36 / year | Physical SIM only · T-Mobile | Needs physical delivery/transit from the US |
| Tello | ~$60+ / year | eSIM, monthly plans | Flexible, roughly double the cost |
| Giffgaff (UK number) | — | UK number | The article's premise: delisted from Taobao/JD/Xianyu in 2026, channels shrinking — treat as fading |

## Process outline (high level, our words)

1. **Device first.** You need an unlocked phone that supports eSIM — non-mainland iPhones (HK/JP/US iPhone XS or later), Pixel 3+, Galaxy S20+ class. Mainland-model iPhones historically lack eSIM; if the daily phone can't take an eSIM, the article's fallback is an eSIM-writer card (xeSIM) — an extra purchase, evaluate separately.
2. **Buy the right listing.** eBay, seller = RedPocket's official store only; choose the $30 annual plan and the **eSIM** variant (or Renewal for an existing line). The activation PIN/code arrives by email; nothing ships.
3. **Activate promptly, from a US context.** The PIN must be activated within about **90 days** of ordering or it expires. RedPocket's help centre (per the 2026-10 check) says activation can only be completed **from inside the US** — in practice the article's readers use a US network environment; if activation is blocked, that is the first suspect. Activation asks for the confirmation code plus the device IMEI/EID, then a ZIP code (which sets the number's area code), and delivers an eSIM QR code by email.
4. **Set the abroad mode before relying on it.** Turn on Wi-Fi Calling and test receiving an SMS after setup (see the roaming warning below — do not assume cellular roaming works).
5. **Renew yearly by buying a new PIN.** eBay plans do **not** auto-renew; a renewal PIN bought on eBay (~$30) beats renewing on the official site (author claims ~$45+). Put a reminder 30 days before the 360-day term ends — an expired line can lose the number.

## Where the article and the independent check disagree — read before buying

- **Roaming is the big one.** The article claims the plan includes 1GB of international roaming data and that SMS arrives over cellular roaming in mainland China. The 2026-10 independent check, citing RedPocket's own help centre, says **eBay plans have no roaming allowance**: abroad, texts mainly arrive over **Wi-Fi Calling**, and cellular roaming needs a paid roaming-credit add-on that may have to be set up while still in the US; eBay's own help page has also said roaming is not supported. Plan on Wi-Fi Calling as the working path; treat any cellular-roaming claim as unverified until tested on the actual line.
- **Term is 360 days, not a calendar year**, and eBay adds sales tax based on the (US) shipping-address state — the article's own checkout screenshot totals $34.75, not $30.00.
- **Activation reliability is mixed.** The author himself reports hitting bugs and slow support during activation; visible replies and review sites include activation failures (including an “Invalid SIM” case and at least one buyer claiming a total loss). Budget patience and buy only via the official store so eBay buyer protection applies.
- **Affiliate links.** The article's eBay link carries a disclosed commission, and its xeSIM link carries the author's code. Prefer navigating to the official RedPocket eBay store directly; same price, no intermediary.

## Pre-buy checklist (our addition — run through this before paying)

- [ ] My receiving device definitely supports eSIM (model + region checked, not assumed), or I have a physical-SIM/transit plan.
- [ ] I can provide a US network context for activation, and I can activate within 90 days of ordering.
- [ ] I understand the abroad plan is Wi-Fi Calling first; I have a stable Wi-Fi setup where codes must arrive.
- [ ] The address I give is one I can defend/explain (account recovery may ask for it). Do **not** follow the article's suggestion of inventing a random address from a map — it can complicate tax, recovery and account review; use a real address you are entitled to use.
- [ ] The number will be registered to services as a long-term identity: I have recorded (privately, not in any repo) the account email, PIN and renewal date, and set a renewal reminder.
- [ ] I accept this is a ~$30 experiment with mediocre support: if the line dies, no critical account should depend on it as its *only* recovery factor — keep a second recovery method on important accounts.

## When this is useful for 古大

- Needing a US number to register/verify Claude, PayPal, Google, TikTok or similar US services, or as the phone leg of a “full US setup” (US VPS + US number + US-region payment/accounts).
- Long-term keepalive only: if the need is heavy US data/calls while physically in the US, these eBay keepalive plans are the wrong tool — recompare regular MVNO plans instead.

## Freshness rule

Any future use of this card must start by re-checking, on the day: (1) the official eBay store's current annual-plan price/term, (2) RedPocket help-centre wording on activation-from-the-US and roaming/Wi-Fi Calling for eBay plans, (3) whether the target service still accepts MVNO numbers for verification (some banks/services reject them). Update this file's dates when re-checked; do not quote the 2026 figures as current.
