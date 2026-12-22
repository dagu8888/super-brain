---
name: livetalking
description: LiveTalking —— 实时交互流式数字人引擎：文字/语音 → LLM → TTS → 口型同步 → WebRTC/RTMP/虚拟摄像头推流。仓库已核实（11,666★/Apache-2.0）。支持 wav2lip/musetalk/ernerf/Ultralight 四种模型、声音克隆、说话被打断、动作编排。未部署（默认只沉淀）。与用户工作的接口：茉莉头像的实时唇形同步正是这条路，但他的 6GB 桌面显卡低于 README 推荐的 RTX 3060 起步线，落地前要先核显卡型号，别默认能跑。
---

# LiveTalking · 实时交互流式数字人

来源：GitHub 仓库 `lipku/LiveTalking`（2026-12-03 用户发来「沉淀学习」）。仓库已一手核实：**11,666★ / 1,900 forks / Apache-2.0 / 2023-12-19 建仓 / 261 commits / 7 个发行版**。一句话：**文字或语音驱动虚拟形象实时说话，口型同步，推流出去**——不是离线生成一段视频，而是能对话、能被打断的直播数字人。

## 核心流程

用户输入文字/音频 → LLM 生成回复（可选）→ TTS 合成语音 → 数字人实时口型同步 → 音视频推流输出。

## 四种数字人模型

- **wav2lip**：经典唇形同步，轻量、快；README 推荐 RTX 3060 及以上（实测 3060 上 60fps、3080Ti 上 120fps）。
- **musetalk**：效果更好、更重；推荐 RTX 3080Ti 及以上（实测 3080Ti 42fps、3090 45fps、4090 72fps）。
- **ernerf**：NeRF 路线。
- **Ultralight-Digital-Human**：超轻量路线。
- 商用版在开源版基础上新增 wav2lipls 及全套增强（性能加速、自适应动作、实时语音互动），付费。

## 能力清单

- 声音克隆。
- **说话可被打断**：数字人说一半能被打断重说（对话感的关键）。
- 全身视频拼接。
- 输出：**WebRTC**（低延迟浏览器推流）、**RTMP**（推到 B 站/YouTube 等直播平台）、**虚拟摄像头**（当成系统摄像头用）。
- 动作编排：不说话时播放自定义视频（待机不冷场）。
- 多并发：每个连接分配唯一 sessionid。
- 自定义数字人形象：`/avatar.html` 上传视频自动生成形象。
- 前端 API 对接：`/human`（文本驱动，echo 复读 / chat 对话两种模式）、`/humanaudio`（音频文件直接播放）、录制、动作编排；另有 Avatar 生成 API 与 Admin 管理 API（全局配置、会话监控、强制停止）。

## 系统架构（四层 + 插件）

- **API 层**：`/human`、`/humanaudio`，sessionid 隔离多用户。
- **逻辑层**：LLM 引擎（对接 Qwen 等）；**TTS 模块化**：EdgeTTS、GPT-SoVITS、CosyVoice、腾讯云等多种方案可换；特征提取：同步提音频 Mel 频谱供口型推理。
- **渲染层**：Wav2Lip/MuseTalk 等模型按音频特征生成口型画面，后处理把口型区域平滑贴回原始高清视频。
- **推流层**：WebRTC / RTMP / 虚拟摄像头。
- **插件系统**：基于 `registry.py` 的去中心化注册，开发者可自行扩展 TTS、Avatar、Output 模块。

## 安装与启动（只记要点，不部署）

- 测试环境：Ubuntu 22.04、Python 3.12、PyTorch 2.9.1、CUDA 12.8。`git clone` → conda 建环境 → 装对应 CUDA 的 torch → `pip install -r requirements.txt`。
- 模型文件不在仓库里：`wav2lip256.pth`（放 `models/`，改名 `wav2lip.pth`）与 `wav2lip256_avatar1.tar.gz`（解压后放 `data/avatars/`）要从夸克网盘或 Google Drive 下。
- 启动：`python app.py --transport webrtc --model wav2lip --avatar_id wav2lip256_avatar1`；服务端需开放 TCP 8010 与 UDP 1–65536。
- 客户端：浏览器开 `http://serverip:8010/index.html` 点"开始连接"，文本框输入即说；语音对话客户端是另一个仓库 lipku/LiveChat；另有 UCloud 镜像、Windows 整合包（夸克）、商用版体验站 livetalking.top。
- Docker：AutoDL / UCloud 镜像。
- 性能红线：后端日志 `inferfps`（GPU 推理帧率）与 `finalfps`（最终推流帧率）**两者都要 ≥25 才算实时**；不说话时的并发看 CPU，同时说话的并发看 GPU。

## 使用场景（README 列的）

虚拟主播/24 小时无人直播带货（LLM 自动生成话术 + 动作编排）、AI 数字人客服（接企业知识库，支持打断重说）、在线教育/培训（教师数字分身）、智能语音助手（音箱/APP 调 `/human`）、大屏讲解、短视频批量制作（API 批量提交文案出数字人出镜视频）。

## 声明与红线

- **水印要求**：基于本项目开发并发布在 B 站、视频号、抖音等平台的视频，**需带上 LiveTalking 水印和标识**——对外发片要留这个。
- **声音克隆只克隆有授权的声音**：自己的声音、或明确授权的配音；不克隆他人声音做冒充。
- **无人直播合规**：各平台对 AI 主播、无人直播有自己的规则（实名、AI 生成内容标识、带货资质），上播前按平台当时的规则核对，别只看技术能不能跑。
- README 里的赞助商（Infistar、APIMart 等）是未验证的营销内容，不是购买证据。

## 与用户现有工作的接口

- **茉莉头像的实时唇形同步，正是这条路**：现在他的视频通话头像是预生成的 7–8 秒无声循环小片 + 另外合成的实时语音，**不是唇形同步的**；2026-11-29 他问过唇形同步怎么做（Wav2Lip、SadTalker、LivePortrait、MuseTalk 四条路线已讲过），10 秒唇形同步样品还在等他点头。LiveTalking 是把这件事做成**实时可对话**的完整方案：茉莉的形象 + 声音克隆 + `/human` 接口驱动，就能边聊边动嘴。
- **显卡是硬门槛**：他台式机是 6GB 显存，README 明确 wav2lip256 推荐 RTX 3060 及以上、musetalk 要 3080Ti 起步——**6GB 卡低于推荐线，落地前必须先核他的显卡具体型号，别默认能跑**。沙箱 VM 无 GPU，更跑不了。
- **与 oral-video-pipeline 的关系**：口播流水线是离线批量出片；LiveTalking 是实时互动出镜——前者做内容，后者做直播/客服，互补不重叠。
- **与 lemo-animi 的关系**：lemo-animi 是定格动画生产；LiveTalking 是真人感数字人直播——两条视频线各管一段。
- **部署状态（2026-12-03）**：未部署、不跑——按默认只沉淀。需要落地时先核显卡型号，再按「安装与启动」一节在台式机上装。
