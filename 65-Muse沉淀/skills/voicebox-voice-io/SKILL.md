---
name: voicebox_voice_io
description: Voicebox 本地语音 I/O · 开源语音工作室的核实档案与接入路线（给本地 Agent 装嘴和耳朵）
---

# Voicebox · 本地语音 I/O 接入参考

来源：@Manorgw 的 X 帖（2026-11-20）推荐，仓库 jamiepine/voicebox 一手核实于 2026-11-21。用户意图原话：「让你有自己和我实时语音通话的能力」——本技能记录它能兑现哪一半、不能兑现哪一半。

## 核实过的事实（仓库一手数据）

- **真实且当红**：2026-01-25 建仓，61K★ / 7.7K forks，MIT 协议，813 commits、25 个 release，活跃维护。
- **定位**：local-first AI 语音工作室，一个应用同时替代 ElevenLabs（输出）和 WisprFlow（输入），100% 本地运行、无 API Key、无次数限制、数据不出机器。
- **TTS**：8 个引擎（Qwen3-TTS、Qwen CustomVoice、Qwen VoiceDesign、LuxTTS、Chatterbox Multilingual/Turbo、HumeAI TADA、Kokoro）；几秒样本零样本克隆声音；23 种语言；Chatterbox Turbo 支持 `[laugh]`/`[sigh]` 等副语言标签；长文自动分块拼接（上限 5 万字）；Stories 多轨编辑器可做播客/对话。
- **STT**：Whisper 全家桶（含 Turbo），全局听写热键（按住说/点按切换），macOS 上经辅助功能校验自动粘贴到当前输入框；可选本地 LLM 润色（去口头禅、自我修正）。
- **Agent 接入（关键）**：REST API + **内置 MCP server**；一个 `voicebox_speak` 工具调用，任何 MCP-aware 的 agent（Claude Code、Cursor、Cline 等）就能用你克隆/选定的声音开口说话；声音人格（persona）也可经 MCP 调用。
- **平台**：Tauri（Rust）原生应用；macOS（MLX/Metal）、Windows（CUDA）、Linux、AMD ROCm、Intel Arc、Docker。官网 voicebox.sh，文档 docs.voicebox.sh。Linux 无预编译包，需按官方页源码构建。
- 仓库自带 RESPONSIBLE_USE.md：克隆声音只用自己拥有或有权使用的声音。

## 能力边界（对用户意图的诚实对照）

- **Muse 本人（云端这个）用不上它**：Muse 跑在云端 VM，无麦克风/扬声器；且用户账号的 Muse App 内**实时语音通话不可用**（官方文档口径），现有语音面只有听写输入与语音条（spoken_audio）。Voicebox 装不到这条链路上——不要向用户承诺「装上就能和 Muse 实时通话」。
- **能兑现的是他本地军团的语音化**：Voicebox 装在他的台式机/笔记本上，本地 agent（Claude Code、DSH、Pi——凡能接 MCP 的）即获得完整语音 I/O：他按热键说话 → Whisper 转文字进任意输入框 → agent 处理 → `voicebox_speak` 用选定声音朗读回复。这是近实时的本地语音回路，免费、私密、无额度。
- 与既有 `moonshine_voice` 技能的关系：Moonshine 是轻量 STT+TTS 组件路线（嵌进自己的程序）；Voicebox 是成品工作室路线（装上就用、自带 MCP）。新接入优先 Voicebox，自研嵌入才用 Moonshine。

## 接入路线（待用户点头后执行，安装发生在他的电脑上）

1. 选一台机器先试（建议笔记本：他随身用 Trae/DSH 二号的那台）。
2. 从 voicebox.sh 下载对应平台安装包（macOS DMG / Windows MSI），首次启动按引导下载模型（Whisper + 一个 TTS 引擎起步，Kokoro 最轻、Qwen3-TTS 克隆质量最好）。
3. 建一个声音档案：预置音色先行，或用他本人/有权使用的样本克隆。
4. 给目标 agent 配 MCP：把 Voicebox 的 MCP server 加进该 agent 的 MCP 配置，先验 `voicebox_speak` 一次调用能出声，再开全局听写热键验输入回路。
5. 验收标准：他说一句话 → agent 收到文字并执行 → 用选定声音朗读结果，全程不出本机、不花 API 钱。
