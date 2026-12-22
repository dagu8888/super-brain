# Moonshine Voice — 轻量本地语音（STT+TTS）接入参考

Source (studied 2026-11-10 at 大古老师's request, learning-inbox item 10): Moonshine on GitHub, by Useful Sensors (now Moonshine AI; founder Pete Warden, of TensorFlow fame). Two repos, don't confuse them: **usefulsensors/moonshine** (the original Oct-2024 release: tiny/base ONNX ASR models) and **moonshine-ai/moonshine** (the current flagship, "Moonshine Voice", launched Feb 2026, ~6.3k stars at 2026-03) — this skill is about the latter, with the former as its model lineage. Primary material read: the moonshine-ai/moonshine README, its docs site (moonshine-voice.readthedocs.io), the project papers (Moonshine, Oct 2024; Flavors of Moonshine, Sep 2025; Moonshine v2: Ergodic Streaming Encoder ASR, Feb 2026), plus independent third-party integration research. **Licence: code and models are MIT by default, in every language and size — the exception is the legacy non-streaming models for languages other than English, which remain under the Moonshine Community License (check its terms before commercial use).** All accuracy/latency figures below are vendor-published (OpenASR leaderboard / vendor tables) until we measure them on our own devices.

**What this skill is:** the reference card for giving the future Super-Brain visualisation console （技术台） a voice — a "butler" the user can talk to. Moonshine is the ears-and-mouth layer: fully on-device speech-to-text and text-to-speech, streaming, no account, no API key, no cloud round-trip. The brain (intent understanding, dispatch, answers) stays with Muse/the chief layer; Moonshine deliberately does not include an LLM.

## What Moonshine Voice actually is

Not just an ASR model — a complete on-device voice toolkit in one library:
- **Microphone capture + VAD** (voice activity detection: knows when you start/stop talking).
- **Streaming STT** — transcribes *while you are still speaking* (v2 "ergodic" sliding-window encoder with encoder caching; partial results via event callbacks, e.g. Python `MicTranscriber` with `on_line_text_changed` / `on_line_completed` listeners).
- **Speaker identification / diarization** — can tell speakers apart.
- **Intent/command recognition** — sentence-embedding matching (Gemma-300M embeddings) so fixed voice commands can be matched semantically on-device, without an LLM call.
- **TTS** — speech synthesis, so the butler can talk back.
- **One library, every platform**: Python (`pip install moonshine-voice`), **JavaScript/WASM (runs in the browser)**, iOS, Android, macOS, Windows, Linux, Raspberry Pi, wearables. CPU-only, no GPU required.

## Languages (the part that matters to us)

- **STT**: English, Spanish, German, **Mandarin**, Japanese, Korean, Vietnamese, Tagalog, Ukrainian, Arabic.
- **TTS**: 16 languages including **Mandarin**.
- So a full Chinese voice loop （听+说） is supported by the toolkit itself. Caveat to verify at build time: the streaming-model family's strongest, best-documented results are English; confirm the exact Mandarin streaming model and measure its error rate on the user's own voice before committing the console to it.

## Model lineup (vendor figures — measure before trusting)

| Model | Params | OpenASR WER (avg) | Latency (vendor) | Fit |
|---|---|---|---|---|
| Tiny Streaming | 34M | 12.00% | 34 ms (MacBook Pro) / 237 ms (Pi 5) | weakest hardware, wake/commands, browser on modest phones |
| Small Streaming | 123M | 7.84% | 73 ms / 527 ms | balanced default for phones/browser |
| Medium Streaming | 245M | 6.65% (below Whisper Large v3's 7.44%) | 107 ms / 802 ms | desktop console, best accuracy |
| Legacy Tiny / Base (non-streaming) | 27M / ~58M | — | — | short clips, voice commands on tiny devices |

Why it beats Whisper for *live* use: Whisper always processes a fixed 30-second window (padding cost on every short command); Moonshine is variable-length — compute scales with the actual utterance — and the v2 encoder is built for streaming partial results. Whisper still wins for long-form batch transcription and breadth of languages.

## Integration sketch — the console butler （技术台管家）

Pipeline: **mic → Moonshine → chief → Moonshine TTS → speaker**, all replaceable parts:
1. **In the console (web)**: load the JavaScript/WASM build in the Space/page; stream mic audio to it; render partial transcripts live (the "heard you" line), final transcript on line-completed. No audio ever leaves the device — a real privacy property worth stating to the user, and it works offline.
2. **Two command lanes**: (a) *fixed console commands* ("打开黄金页 / 播报状态 / 刷新数据") matched on-device by the intent recognizer — instant, no LLM cost; (b) *free speech* → transcript goes to Muse （幕僚长） as a normal instruction, exactly like a typed message.
3. **Replies**: short answers spoken via Moonshine TTS (Mandarin); long answers shown on screen and only summarised aloud. Status reports ("谁在线、谁跑通了") are the killer use case: ask while walking, hear the answer.
4. **Speaker ID** can gate the butler to the user's own voice on shared machines.
5. **Hard rule — voice is an input channel, not an authorisation**: any voice command that would dispatch tasks, change production, delete, or spend still goes through the same on-screen confirmation/approval as a typed command. The butler never treats "it sounded like the user" as a signature.

On the DSH machines the same stack runs via the Python package, so a machine-local voice front-end (for a machine that has a mic) uses identical models and behaviour.

## Selection guidance

- Browser/phone console → Small Streaming default, Tiny Streaming fallback for weak devices; desktop console → Medium Streaming.
- If a future need is long-meeting transcription in many languages, that is Whisper/faster-whisper territory, not Moonshine's.
- Always budget one test session: record the user giving 20 typical console commands in Mandarin, measure the real error rate and latency on the actual target device, then pick the model size. Vendor WER is measured on audiobooks, not on a person giving orders to his agent legion.

## Limits

- Vendor numbers (WER, "100× faster", latencies) are the project's own published tables/leaderboard entries — plausible and third-party-corroborated in direction, but not yet measured by us.
- The toolkit is young (Voice launched Feb 2026; package versions still 0.x in late 2026) — APIs may move; pin versions.
- No wake-word product polish and no LLM: wake behaviour, dialogue management and the brain are ours to build (openWakeWord-style gating or push-to-talk are both viable; push-to-talk is the honest v1).
- Legacy non-streaming non-English models carry the Community License, not MIT — prefer the streaming models or check terms.
