---
name: scenario_blender
description: Scenario for Blender —— 在 Blender 5.0+ 视口里做 AI 图片/视频/3D/PBR 材质生成，外加本地 MCP 服务器让 Agent 直接读写场景。仓库已核实（1,503★/GPL-3.0-or-later/试验性/最新 0.13.1）。关键事实：要 Scenario 账号 + API key/secret，生成按 Creative Units 付费；本地 MCP 无需凭证但任何本机程序都能连上、会花你的钱。沙箱已做无头部署验证（装 + MCP 握手），生成未验证。部署状态见 ~/workspace/scenario-blender/DEPLOY-REPORT-20261202.md。
---

# Scenario for Blender · AI 生成进视口 + Agent 直连

来源：GitHub 仓库 `scenario-labs/blender-plugin`（2026-12-02 用户发来「沉淀学习部署」）。仓库已一手核实：**1,503★ / 165 forks / GPL-3.0-or-later / 2026-08-30 建仓 / 583 commits / 24 个发行版 / 最新 0.13.1（2026-11-12）**。一句话：**把 Scenario 的 AI 图片、视频、3D、PBR 材质、音频、360 环境生成搬进 Blender 视口，再加一个本地 MCP 服务器，让 Agent 直接操作场景**。README 自标 **Experimental（试验性）**——先读 known limitations 再依赖它。

## 它是什么

- 一个 Blender **5.0+ 扩展**（Python，绑定了 SDK 依赖 wheels），不是独立软件。CI 覆盖 Blender 5.0.1 / 5.1.2 / 5.2.3（Linux/Windows）。
- 工作方式：视口按 **N** 打开 Scenario 面板（或视口顶栏按钮），选 lane（通道）+ 模型，写提示词、加参考图，先看费用估算再按 Generate；结果进 Generations 和你指定的输出文件夹，可查看或导入。
- 另有扩展 Studio 视图（跑工作流、浏览 Library 资产）与悬浮 composer（在视口里直达当前 lane）。

## 九条 lane（功能）

| Lane | 干什么 |
|---|---|
| Image | 文字或参考图生成图片；结果可当贴图或参考 |
| Video | 提示词、图片或场景 playblast 生成视频 |
| 3D | 生成网格；对选中网格跑提供方编辑任务并把保存的编辑应用回去 |
| Materials | 生成保存的 PBR 贴图集，明确应用到选中的网格材质槽 |
| Audio | 生成语音、音乐、音效，加进 sequencer |
| Render Image / Render Video | 用场景截图 + 风格参考出静帧；时间线截图 + 相机路径规划器 + 风格参考出视频 |
| Blockout | 一段场景描述 → 灰盒布局（greybox），可再细化或重建（0.13.0 起有 Best/Fast 模型、密度档、参考图、明码标价的 Generate 按钮） |
| Environment | 生成 360 全景、HDRI 和 upscale，应用到场景 World |
| Film tasks | 一份 JSON 菜谱 → 镜头、时间线、审片场景、导出视频（导出要明确批准目的地） |

另有提示词工具 + 模型选择器（提示词助手本身也会花 credits）。

## 花钱的规则（先看清再按 Generate）

- **要 Scenario 账号 + API 访问权限**：浏览器登录，或 API key + secret。生成与提示词助手按 **Creative Units (CU)** 消费；模型、参数、参考图都会影响价格，**生成前一定看估算**。0.13.0 加了 spend guard（消费 guard）、结果网格和一键截图。
- **没有免费生成的承诺**：README 没写新号赠金。用户没闲钱——这条的完整落地必须先确认账号与 CU 余额，绝不默认能白嫖。
- 费用预览在编辑时就会把提示词和参数发到 `api.cloud.scenario.com`（还没按 Generate 就已经发了）。

## Agents (MCP)——这条最值得注意

- 本地服务器 `scenario-blender`，默认端点 **`http://127.0.0.1:9876/mcp`**。面板里的 **Connect 按钮**可一键把它写进 Claude Code、Codex、Cursor、Claude Desktop 的 MCP 配置。
- **本地 MCP 不需要凭证**——任何本机程序都能连上；连上的 Agent 能读场景、能请求付费生成。**任意 Python 执行是单独的 opt-in 权限，默认关闭**，别随手打开。
- 另有托管的 `mcp.scenario.com`（平台级收藏、训练、工作流与用量，不用 Blender 也能连）；两者按需都接。
- 无头入口：`blender --background scene.blend --command scenario_blender`。
- MCP 安全加固（0.11–0.12 陆续补的）：Host 检查、空闲 socket 超时、限制 Agent 上传、只绑配置的端口、超大 execute_python 结果只报大小、重复付费请求会被拒绝（一个未确认的付费请求在途时，第二个会被拦下）。

## 安装（两条路）

- **推荐：官方扩展仓库**（能自动更新）：Blender 里 Edit > Preferences > System > Network 先开 Allow Online Access；Get Extensions > Repositories > Add Remote Repository，填 `https://blender.scenario.com/repo/index.json`；搜 Scenario 安装。仓库提供 0.10.0 以上的版本。
- **ZIP**：从 releases 页下 `scenario-<version>.zip`（保持压缩包原样），拖进 Blender 窗口或 Get Extensions > Install from Disk。**ZIP 版不会自己更新**，要手动重装或改走仓库（切换前先卸载 ZIP 版——卸载会删掉它的存储，包括已存任务和视频/音频/Film 审片附加的媒体；云端历史在 Generations 的 Project history 里还在）。**不要两个版本同时装**。
- **验真**：带 SHA256SUMS 的 release 可 `sha256sum -c SHA256SUMS` 校验；有 gh 的再跑 `gh attestation verify scenario-<version>.zip -R scenario-labs/blender-plugin`。老 `v*` release 两样都没有。
- 为什么不在 extensions.blender.org：Blender 官方扩展平台的条款限制依赖外部注册/密钥/付费的功能，Scenario 要账号与凭证，所以走自有仓库。
- 认证三档：**Sign in with Scenario**（浏览器登录，会话存在扩展私有状态文件夹、后台刷新，不进 userpref.blend 或 .blend 文件）、**Saved in Blender**（偏好设置里贴 key + secret，点 Test connection；注意：Blender 把保存的 key 存在偏好设置里，**不是系统钥匙串**）、**Environment**（明确选一对环境变量）。
- 首次设置：选输出文件夹；匿名使用数据默认关闭（0.12.0 起装完会问一次是否分享）。

## 隐私：什么会离开本机

- 费用预览：提示词 + 参数 → api.cloud.scenario.com。
- 上传参考：文件、场景截图、导出的网格。
- 目录、缩略图、结果预览从 Scenario 加载；云端历史与 Library 按需加载。
- 浏览器登录的 token 往来在 clerk.scenario.com；匿名使用数据与反馈去 blender.scenario.com（默认关闭）。
- **本地 MCP 连上的 Agent 能读你的场景、能用你的账号请求付费工作**——127.0.0.1 只绑本机，别把它暴露到局域网或公网。
- 保存的 key、提示词、任务状态、媒体留在 Blender 偏好设置、扩展存储或输出文件里。

## 许可证

- 第一方扩展代码 **GPL-3.0-or-later**（Blender 插件调 bpy 必须 GPL 兼容）。Unity 那个同名插件是 MIT；Scenario 给 Agent 用的 skills 也是 MIT。
- 商标另算："Scenario" 与 logo 属 Scenario Inc.，Blender 商标属 Blender Foundation；本扩展与 Blender 基金会无关、未经其背书。
- 本地 MCP 设计参考了 Blender Lab 的 blender_mcp（GPL-3.0-or-later）。

## 与用户现有工作的接口

- **3MF 模型那件事**：用户 2026-11-29 想要设定图的 3D 高清全彩 3MF 模型，Hugging Face 免费额度路线卡住了。Scenario 的 **3D lane（文字/图片生网格）+ Materials lane（PBR 贴图）** 是另一条候选路线：Blender 里直接生网格、上材质、再导出 3MF。但注意：这条路要 Scenario 账号 + CU 付费，先确认他有没有账号、愿不愿意为这一次付费——没确认前不承诺。
- **真正的部署地是他的台式机**：台式机有 6GB GPU、DSH一号在上面，Blender 跑在那里才有意义；沙箱 VM 无 GPU、内存紧，只适合装起来验 MCP 握手。部署包与报告在 `~/workspace/scenario-blender/`。
- **与 claude-video/watch、MoneyPrinterTurbo 的关系**：watch 是「看片验收」，MPT 是「批量出短视频」，Scenario 是「在 3D 场景里生成与改资产」——三条线各管一段，MCP 是把 Agent 接进 Blender 的那根线。
- **部署状态（2026-12-02 已删，用户下令清理）**：沙箱无头部署曾验证通过（Blender 5.2.4 LTS + 扩展 0.13.1 安装启用 + MCP initialize 握手成功，tools/list 共 88 个工具，scene_summary 只读调用成功；生成类功能因无 Scenario 凭证未验证），但无付费 Scenario 账号就完全没用，用户 2026-12-02 下令直接清理，`~/workspace/scenario-blender/` 整个目录已删（腾出 1.6GB），验证结论保留在本技能里；有账号后按「安装」一节重装即可。GitHub 直链曾 404，实际从官方扩展仓库索引取包并 SHA256 校验通过；download.blender.org 被本机出口 IP 屏蔽，Blender 来自 NLUUG 镜像。
