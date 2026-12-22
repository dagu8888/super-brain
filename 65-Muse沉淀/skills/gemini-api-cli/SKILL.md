---
name: gemini_api_cli
description: Gemini API CLI · Google 官方实验性命令行：让 Muse 经 shell 调用 Gemini 文本/生图/语音/视频/分析与托管 Agent 的部署档案与用法
---

# Gemini API CLI · 接入参考

来源：用户 2026-11-26 主聊直发 GitHub 链接「学习沉淀部署」。仓库 google-gemini/gemini-api-cli 一手核实于 2026-11-26（仓库页 + 完整 README + 安装脚本全文预审）。这正是 2026-11-20 用户把 Gemini 献作 Muse 助手时缺的那根插头：消费版会员不能被调用，API 密钥 + 这个官方 CLI 才是正路。

## 核实过的事实（仓库一手数据）

- **Google 官方组织出品、实验性**：2026-04-29 建仓，3,333★ / 240 forks，224 commits、12 个 release，Apache-2.0。官方自标 experimental；反馈走 GitHub Issue，不收 PR。当前版本 **v0.5.0**（2026-11-20 构建）。
- **形态**：单个 Go 二进制 `gemini-api`，无状态，每次调用独立；专为有 shell 的 Agent（Claude Code、Codex 等）无头调用设计。
- **能力面**（命令 → 默认模型，以仓库 README 为准，实际以 `gemini-api models list` 实时查询为准）：
  - `generate` 文本/多模态生成（gemini-4-hydrogen）
  - `image` 生图与改图（gemini-nano-banana-2.1）——闲鱼封面、小红书封面的正解
  - `tts` 语音合成（gemini-3.8-flash-tts，支持多说话人 `--multi-speaker`）
  - `music` 音乐生成（lyria-3.5）、`video` 视频生成/编辑（gemini-omni-1.2-flash）
  - `analyze` 分析 PDF/图片/音频/视频/CSV/YouTube 链接；`transcribe` 转写为 md/text/json/srt（gemini-3.5-transcribe）
  - `agent` 托管 Agent：run/status/cancel，后台跑、凭 interaction ID 取结果；另有 files（Files API，48 小时保留）、voices、environments、webhooks、triggers
- **对 Agent 友好的设计**：自描述接口（`--help` / `--usage` 输出完整命令树 KDL / `--schema` 输出请求体 JSON Schema）；`--dry-run` 离线校验并打印脱敏后的请求（不联网、不读钥匙串）；`--output-format json|toon` + `--jq` 内联取字段；退出码区分成功 0 / 运行失败 1 / 用法错误 2 / 鉴权失败 3；`--agent-mode` 给结构化错误信封。
- **鉴权**：Google AI Studio 签发的 API 密钥，三种供法——环境变量 `GEMINI_API_KEY`、`gemini-api configure --api-key`（存 OS 钥匙串或 `~/.config/gemini-api/config.yaml`）、`auth login`；`gemini-api whoami` 随时查当前配置与凭据来源。

## 本机部署状态（2026-11-26 已落地一半）

- 安装脚本已全文预审（只从官方 Releases 下载对应平台压缩包、解压、放单个二进制，无多余动作）；以 `GEMINI_INSTALL_DIR=$HOME/.local/bin` 强制装入家目录（不碰 /usr/local，防 VM 更换丢失——同 Pi 的教训）。
- 已验：`gemini-api version` = 0.5.0；`whoami` 正常（配置文件 `~/.config/gemini-api/config.yaml`）；`generate --dry-run` 离线校验通过（目标 generativelanguage.googleapis.com/v1beta/interactions，凭据脱敏）。
- **未完成：密钥**。2026-11-26 已再次弹出安全录入卡（provider `custom.google-gemini`，密钥经 `x-goog-api-key` 头注入）。密钥只进 Secure Vault，Muse 永不接触明文；用户填完后，Muse 补连接器文档并把密钥经保险库路线喂给 CLI，然后跑第一次真实调用验收——**在那之前不许宣称 Gemini 已接通**。

## 与用户资产的关系

- **闲鱼/小红书封面**：此前封面被用户评「一言难尽」，正缺一个能打的生图引擎；nano-banana 接通后由 Muse 出图、按 `ui_ux_pro_max` 检查单验收。
- **口播流水线**：`transcribe`（srt 直出）与 `tts` 是现成备选件，落地前先与既有路线比一轮质量再换。
- **第二意见**：`analyze` 可把 PDF/录音/视频直接喂给 Gemini 做交叉复核，与 Parallel 分工不冲突。
- **费用纪律**：消费版 Gemini 会员 ≠ API 额度；API 有免费层，超了按 Google 价目计费。调用保持一事一议、范围收窄，不挂后台批量任务（与冬眠/额度纪律一致）。

## 状态

- 2026-11-26：已核实、已沉淀为本技能、已记入学习沉淀台账（条目 41）；二进制已部署并离线验通。**就差密钥**：等用户在安全录入卡填入 AI Studio 密钥，随后 Muse 完成接线 + 首次真实调用验收。
