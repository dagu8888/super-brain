# Douyin Video Link Reading

## Primary route: the installed no-login extractor

- For any Douyin link the user sends, run the local extractor first: `~/workspace/douyin-extractor/extract.sh '<short link|video URL|aweme_id>'`. It prints title, author, stats and description plus the full spoken copy, using a guest-identity detail API, download and FunASR transcription. Use `--json` for JSON and `--no-transcribe` for metadata only. Full notes are in `~/workspace/douyin-extractor/README-local.md`, to open with `muse.read` when the extractor fails or its flags are in question. Verified end to end on 2026-12-21 on two videos, 26 seconds and 612 seconds.

- It uses visitor identity only, with no account, no login, no QR scan and no user cookies. The identity cache lasts about 6 hours and remints itself on rejection. Keep a human pace, because the guest identity has a rate budget.

- Expect ASR homophone and segmentation errors, and note that burned-in on-screen text is not transcribed. Correct homophones by context when distilling, and flag any golden-quote wording as ASR-derived unless it is verified against subtitles.

- If the extractor fails, for example on a platform signature upgrade or a rate limit, update it with `git -C ~/workspace/douyin-extractor/repo pull` and retest. Browser reading below is the fallback, and say plainly that it is the fallback.

## Route the link skill first, never browser first

- Treat a Douyin or TikTok link the user sends, including a `v.douyin.com` short link inside pasted share text, as a video reading task and extract the link before anything else.

- Check the no-login route in `~/workspace/custom-skills/no-login-link-reading/SKILL.md` in the same pass, because its visitor-first order governs which tool you try next.

- Use `browser.browse` for the video page only as the last route, after the extractor and other no-login checks, and say plainly that it is the fallback, since the logged-out page can hide the center of the video behind a login modal and play muted.

- When the extractor is temporarily down or being repaired and the browser would only give a degraded partial read, say so and let the user choose waiting for the full-text route over a partial read now, instead of starting the degraded read by default.

## Keep account routes out of a reading task

- Never ask the user to log in, scan a code, or authorize an account so a sent link can be read, and never present that as an option, a future convenience, or the price of a fuller read. This is his explicit order of 2026-12-21: "我不可能给你登的". A route that needs his account is dead for this task, so find a no-login route or report plainly what could and could not be read.

- Treat an expired official CLI authorization the same way. Do not report it as a user action to take. Move to the extractor or another no-login route and name only the route you will actually take.

- Use the official CLI for a sent link only when it is already authorized, its own help or skill body verifies a read command for that link, and the extractor cannot read it. Never assert a parse or download command exists from memory alone.

- Keep every write operation out of a reading task, so viewing a sent link never likes, comments, follows or posts anything.

## Search GitHub yourself when no installed tool fits

- Search GitHub yourself for a maintained no-account Douyin or TikTok parser when the extractor and other installed no-login tools cannot read the link.

- Judge a candidate by recent maintenance, license, whether it needs the user account or cookies, what it installs, and whether it survives on the machine where it would run.

- Treat a heavy or container based candidate as a deployment decision for the user, naming where it would live and what it costs to keep, and never install it silently on an ephemeral machine.

- Present the found candidate as the choice, instead of reporting a limitation and leaving the search to the user. Do not pair it with a login or scan route.

## Read the video and label what stayed unverified

- Resolve the short link to the real video address and record the title, author, duration and publish time from the source you actually read.

- Get the transcript or on-screen text through the chosen tool where it offers one, and fall back to frame by frame observation only when no text route works.

- Treat an empty transcript as a signal to check the frames, not as an empty video. A text-card or music-only video can carry its whole content in burned-in frames, and a truncated on-screen list stays labelled truncated rather than completed by guesswork.

- Label every part you could not see or hear as unverified, including text hidden behind a login modal, muted audio, and any prompt or model answer the video does not show in full.

- Separate what the video claims from what it proves, checking for editing, after-the-fact captions and missing attempts before calling a demonstration real.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the original video file only when every no-login route leaves the decisive frames or audio unverified, and read that file directly instead of guessing.
