---
name: openai_official_skills
description: OpenAI 官方 12 个 Skills 全集核实与处置索引：skill-creator、game-studio、imagegen、hatch-pet、playwright、chatgpt-apps、jupyter-notebook、define-goal、security-best-practices、security-threat-model、openai-docs、screenshot。旧仓 openai/skills 已弃用，最新在 openai/plugins。5 个已适配成本地技能，7 个只记索引。触发词：「OpenAI 官方技能」「那 12 个技能」。
---

# OpenAI 官方 12 Skills · 核实与处置

来源：用户 2026-12-12 转发的帖子（「OpenAI 官方免费公开的 12 个 Skills」+ 懒人提示词），学习收件箱条目 62。两个仓库都一手核实并浅克隆逐个读过 SKILL.md：

- `openai/skills`（29,474★，2025-11-25 建仓）：**README 明说已弃用**，帖子这句属实。结构 `skills/.system`（Codex 内置）+ `skills/.curated`（精选）+ `skills/.experimental`（空）。每技能自带 LICENSE.txt，核到的都是 Apache-2.0。
- `openai/plugins`（8,649★，2026-03-04 建仓，314 commits）：Codex 插件示例集，60 个插件，每个 `plugins/<name>/` 带 `.codex-plugin/plugin.json`，可含 skills/、.mcp.json、hooks.json 等——game-studio 只有 skills/references/scripts/assets，无 hooks、无 MCP。

## 12 个逐个处置

**已适配成本地技能（5 个，方法蒸馏、自己的话、映射到我的工具）：**

1. **skill-creator**（.system）→ `skill_creator_method`：造技能的元方法。验收实测：它的 quick_validate.py 在沙箱直接能跑，sherlock 技能验过有效；apple_design 被它标了下划线命名（Codex 要连字符，我的 custom-skills 惯例是下划线，检索不受影响——是惯例差异不是缺陷）。
2. **define-goal**（.curated，纯方法无脚本）→ `define_goal`：把模糊意图变成可测目标，映射到 user_goal 工具。
3. **security-best-practices**（.curated，方法 + 10 份框架参考）→ `security_best_practices`：Python/JS-TS/Go 框架安全评审，参考文件按需从上游取。
4. **security-threat-model**（.curated，纯方法）→ `security_threat_model`：仓库级威胁建模，FDE 客户与 Super-Brain 审计可用。
5. **game-studio**（plugins，MIT v0.1.2，9 个子技能 + 16 份参考）→ `game_studio`：网页游戏选栈与路由，Space 做游戏时用。

**只记索引（7 个，已有等价能力或平台不对口）：**

6. **imagegen**（.system）：靠 Codex 内置 image_gen 工具，CLI 兜底要 OPENAI_API_KEY（他没有、也不花钱）。我已有媒体生成工具。它的 prompting 参考（references/prompting.md、sample-prompts.md）写提示词时可借。
7. **hatch-pet**（.curated）：Codex 电子宠物精灵图，依赖 $imagegen 系统技能与 CODEX_HOME 路径。确定性图集管线（8×9 图集、QA 接触表、pet.json 打包）的思路可借给头像动画，整包不装。
8. **playwright**（.curated）：playwright-cli 经 npx 包装驱动浏览器。我有真浏览器，browser-use-webui（条目 57）已覆盖这条线。
9. **chatgpt-apps**（.curated）：ChatGPT Apps SDK（MCP 服务器 + widget UI），不是他的平台。
10. **jupyter-notebook**（.curated）：模板 + new_notebook.py 脚手架，要 uv 装 jupyterlab/ipykernel。我能直接跑 Python，笔记本脚手架收益小。
11. **openai-docs**（.system）：靠 OpenAI 文档 MCP 服务器（未连接）+ Codex 手册助手。它「只查官方域名」的兜底纪律值得学，整包不装。
12. **screenshot**（.curated）：操作系统级桌面截图（macOS Swift 助手 + PowerShell）。沙箱无桌面，浏览器截图已有。

## 安全核查结论

12 个逐个看过结构：SKILL.md + scripts/ + references/ + agents/openai.yaml，无 hooks、无 MCP 配置、无遥测声明；skill-creator 与 game-studio 的脚本 grep 过，无 curl/urllib/subprocess/eval。真正的外联点只有三个且都明示：imagegen CLI 要 OPENAI_API_KEY、openai-docs 要文档 MCP、playwright 经 npx 拉 playwright-cli。没有植入文件式的话术——它们是给 Codex 的工作手册，适配时只取方法、不搬原文、不继承其工具假设。

## 与他的资产的关系

- 造技能的方法与女娲（条目 51）的蒸馏验证互补：女娲管「蒸馏一个人」，skill-creator 管「一个技能文件怎么写才触发得准」。
- 安全两件套进 FDE 交付工具箱：客户系统上线前威胁建模 + 框架安全评审，报告格式现成。
- define-goal 与系统 goals 技能分工：那个管目标的存续管理，这个管目标写得可不可测。
- game-studio 给 Space 游戏留了选栈口径：2D 默认 Phaser，3D 默认 Three.js / React Three Fiber，GLB 为交付格式。
