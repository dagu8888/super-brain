---
name: voxcpm_voice
description: VoxCPM 语音合成 · OpenBMB 开源 TTS 模型的核实档案与接入路线（给 Muse 和本地 Agent 配一个固定人设音色）
---

# VoxCPM · 语音合成接入参考

来源：用户 2026-11-23 主聊直发 GitHub 链接，附言「这个能让你说话了」。仓库 OpenBMB/VoxCPM 一手核实于 2026-11-23（GitHub 仓库页 + 完整 README）。本技能记录它能兑现哪一半、不能兑现哪一半，与条目 35（其二）`voicebox_voice_io` 互补：Voicebox 是带耳朵（STT）+ MCP 的成品工作室，VoxCPM 是单一高质量 TTS 引擎（只有嘴）。

## 核实过的事实（仓库一手数据）

- **真实且当红**：2025-09-16 建仓，42,891★ / 4,905 forks，Apache-2.0（权重与代码均可商用），185 commits、14 个 release，活跃维护。出品方 OpenBMB（面壁智能 MiniCPM 团队）。
- **当前版本 VoxCPM2**（2026-04 发布）：2B 参数，MiniCPM-4 骨干，200 万+小时多语种语音训练；无分词器（tokenizer-free）扩散自回归架构，直接生成连续语音表征，主打自然与表现力。
- **语言**：30 种语言含中文，另支持 9 种中文方言（四川话、粤语、吴语、东北话、河南话、陕西话、山东话、天津话、闽南话）；输入无需语言标签。
- **三种生成模式**：
  - **Voice Design（音色设计）**：只用一句自然语言描述（性别/年龄/音色/情绪/语速）凭空造一个新音色，无需任何参考音频——给 Muse 定制固定人设声音走这条。
  - **Controllable Cloning（可控克隆）**：几秒参考音频克隆音色，还可叠加风格指令调情绪/语速/表达。
  - **Ultimate Cloning（极致克隆）**：参考音频 + 其逐字稿做续写式克隆，连节奏、情绪、细节都复刻。
- **音质与速度**：输出 48kHz 录音室级（AudioVAE V2 内置超分）；流式 API；RTF 约 0.3（RTX 4090、原生 PyTorch），Nano-vLLM 加速约 0.13；vLLM-Omni 提供 OpenAI 兼容的 `/v1/audio/speech` 服务端点；另有 llama.cpp-omni 端侧推理路线。支持 LoRA 微调。
- **安装与环境**：`pip install voxcpm`；Python ≥3.10（<3.13）、PyTorch ≥2.5、CUDA ≥12；`--device` 可选 auto/cpu/mps/cuda。CLI：`voxcpm design` / `voxcpm clone` / `voxcpm batch`。权重在 Hugging Face（openbmb/VoxCPM2）与 ModelScope 双源。

## 能力边界（对用户意图的诚实对照）

- **只有嘴、没有耳朵**：VoxCPM 是纯 TTS，不做识别。它能让 Muse 的文字变成高质量语音（语音条、口播配音、本地 Agent 朗读），但**给不了云端 Muse 实时双向通话**——与 Voicebox 同一条边界：Muse 跑在云端 VM、无麦克风/扬声器，用户账号亦无实时语音通道。不要向用户承诺「装上就能实时通话」。
- **要显卡才实用**：2B 模型在 Muse 的云 VM（无 GPU、共享 CPU）上跑不切实际。落点只能是带 NVIDIA 显卡的本地机器（首选用户台式机，DSH 一号所在机）或另租 GPU；台式机显卡型号已于 2026-11-23 向用户询问，待回复后判断 RTF 与显存（2B 模型权重约 4GB 级，另加运行时开销）。
- **与既有语音资产的关系**：口播流水线（`oral_video_pipeline`）现用平台 AI 配音；VoxCPM 落地后可替换为「一个固定人设音色贯穿所有视频」，一致性与辨识度更好。Voicebox 路线解决本地 Agent 的听+说闭环；VoxCPM 解决「声音本身的质量与人格」。两者不冲突，可叠加（Voicebox 内含多个 TTS 引擎，VoxCPM 走独立服务/CLI 路线）。
- **克隆伦理**：只克隆自己拥有或有权使用的声音（用户本人、其虚拟形象的设定音色）；不克隆他人声音做冒充用途。仓库自带 Risks and Limitations 一节。

## 接入路线（待用户点头 + 显卡型号确认后执行）

1. 确认台式机显卡型号与显存；达标（建议 NVIDIA ≥8GB 显存）则在该机由 DSH 本地部署：`pip install voxcpm` + 从 ModelScope 拉 VoxCPM2 权重（国内源更快）。
2. 先用 Voice Design 按虚拟形象的人设生成 3 个候选音色样本，交用户挑选定版（音色一经选定即为 Muse 的固定声音，不随意更换）。
3. 打通回路：Muse 在云端写稿 → 经总线把文本发给台式机上的 VoxCPM 服务 → 生成 wav 回传 → Muse 以语音条/视频配音交付。先跑通一条 30 秒样音验收，再接进口播流水线。
4. 若台式机显卡不达标：备选为租用按量 GPU 云主机跑 vLLM-Omni 服务（产生费用，须用户单独点头），或暂缓、只保留本档案。

## 状态

- 2026-11-23：已核实、已沉淀为本技能、已记入学习沉淀台账（条目 38）。**未安装到任何机器**；安装与试跑等用户回复显卡型号并点头。
