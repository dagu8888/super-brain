---
name: oral-video-pipeline
description: 口播视频全自动流水线 — 大古老师发来文案，Muse 直接交一条完整可用的口播成片（AI 合成配音 + 按段补画面 + 烧录字幕 + 剪辑合成），并同步登记「AI 视频工作流」空间的项目阶段。用户发口播稿/短视频文案并要成片时调用。
---

# 口播视频全自动流水线（大古老师 2026-11-20 定的规矩）

规矩原文口径：文案发来，不许只交一段画面或半成品——配音（AI 合成）、该补的画面、字幕、剪辑全部自己整好，交一条完整可用的口播视频；同时在「AI 视频工作流」空间（slug `ai-shi-pin-gong-zuo-liu`）登记/推进项目。

## 流水线（已于 2026-11-20 用 PAOF 稿实跑通一遍）

1. **登记项目**：空间 action `addproject`（标题、口播稿全文存 storyboard_notes、素材清单存 asset_checklist），阶段随进度用 `moveproject`/`updateproject` 推进：topic → storyboard → assets → generate → edit → ready → published。没做完的阶段不许冒充 ready。
2. **配音**：`/opt/hatch/bin/tts speak --language zh --text-stdin --output narration.mp3`（默认声音 Helio；文案逐字读，不改字）。合成后用 ffprobe 测真实时长 D——后面所有时间轴以 D 为准。
3. **画面（默认风格：简洁 web-coding 动画，2026-11-20 用户定的方向）**：不用真人实景 AI 视频——渲染慢、观感不稳、烧额度。默认改用代码动画演示文案：HTML/CSS/JS 或代码绘帧（PIL）做信息图式动画（节点网络、数据流线条、文字排版动画、概念示意图），科技感、纯粹、不炫 3D；**但必须有审美**——参照宣言海报那套：深墨底 + 单一强调色（火花橙）、细线条、克制留白、字体分工（标题衬线/正文无衬线/标签等宽），可借 `diagram_design` 的纪律。做完本地渲染成段（ffmpeg 合帧），规格与配音时长对齐。只有用户明确要求实景/真人画面时才走 `media.generate_video` 逐段生成（每条用户消息最多 6 条；每段常见 1280×720、10 秒）。
4. **时间轴分配（铁律，2026-11-28 指导灵视频教训）**：字幕和画面段长必须按配音实测时间对齐，禁止按字数比例分配——TTS 有快有慢，按字数分必然越往后飘越远（指导灵成片实测最大漂移 56 秒）。做法：用 faster-whisper（base 模型即可，CPU）对 narration.mp3 做词级时间戳，把识别结果对齐到文案分句，逐条字幕取对应词的真实起止时间生成 SRT；每段画面时长取该段配音的实测时长，不足的循环、过长的截断。验收时抽帧核对字幕与该时刻配音内容是否一致，不只看字幕有没有出界。
5. **合成**（ffmpeg，本机 8.x 可用）：
   - 每段：`-stream_loop -1 -i clip -t 段时长 -vf scale=1280:720,fps=30,format=yuv420p -an`（短了循环、长了截断，统一规格后 concat demuxer `-c copy` 拼接）。
   - 成片：画面 + narration.mp3，`-vf subtitles=subs.srt:force_style='FontName=Noto Sans CJK SC,FontSize=22,...,Alignment=2,MarginV=26,Bold=1'` 烧字幕，音频 AAC 192k，`-shortest`。
   - 参考实现：`~/workspace/your_files/paof-video/build.py`（PAOF 那条的完整脚本，换稿时改 segs/subs 两处即可）。
6. **验收再交付**：ffprobe 核成片时长≈D、有音轨、文件大小合理；抽帧看字幕没出界。成品放 `~/workspace/your_files/<项目>/` 并在聊天里以附件交付，同时把空间项目推到 ready（待发布），progress_notes 写清成片路径。

## 红线与诚实口径

- 文案是用户的，一字不改（配音、字幕、项目备注里都用原文）。
- 画面是 AI 生成的示意画面，不声称与每句台词逐帧对应。
- 发布（发 X / 抖音等对外操作）不在流水线内——成片交到「待发布」为止，发布要用户点头。
- 6 条/消息的生成上限撞到时：先用已有素材和循环拼接顶住全长，缺的段落下一条消息补，不许拿半成品冒充成片。
