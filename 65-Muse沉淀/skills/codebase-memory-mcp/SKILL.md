# codebase-memory-mcp — 本地代码记忆 MCP 服务器

> 仓库 `DeusData/codebase-memory-mcp`（49,756★，MIT，2026-02-24 建仓）。本地代码智能：把代码、文档、配置、基础设施连成持久知识图谱，Agent 用 MCP 查图而不是反复读文件。本地已部署：`~/workspace/codebase-memory-mcp/bin/codebase-memory-mcp`（0.12.1，约 330MB，`--skip-config` 纯二进制安装），2026-12-08 实测索引 Super-Brain 知识库通过。

## 它是什么，不是什么

- 是：原生 C 后端 MCP 服务器，17 个 MCP 工具；vendored tree-sitter 语法解析，165 种语言；Hybrid LSP 类型解析；图谱覆盖代码、文档（Markdown/PDF/ADR）、Docker/K8s/Helm/Terraform/Ansible/CI 配置；跨服务、跨仓库链接；变更影响分析（改了哪里会影响哪里）、Smart CI 测试选择。索引与查询不需要任何托管服务或 API Key，全程本地。
- 不是：代码生成器、不是聊天机器人、不是云端服务。它只回答“代码长什么样、谁调谁、改了会波及谁”——写代码还是 Agent 自己写。
- 性能说法（作者口径，带测量页）：聚焦图查询可省 token、少读文件；以实测为准，别当承诺。

## 本地用法（已验证）

二进制在 `~/workspace/codebase-memory-mcp/bin/codebase-memory-mcp`，不在 PATH，用全路径或加进 PATH。

```bash
codebase-memory-mcp --version            # 0.12.1
codebase-memory-mcp --help               # 全量命令与 17 个工具列表
codebase-memory-mcp cli --json index_repository --repo-path <路径> --mode fast|moderate|full
codebase-memory-mcp cli --json search_graph --project <项目名> --query "关键词" --limit 5
codebase-memory-mcp cli --json index_status --project <项目名>
codebase-memory-mcp cli --json list_projects
```

- 模式：`fast` 只过滤索引（最快，冒烟用）、`moderate` 过滤+语义、`full` 全部+语义、`cross-repo-intelligence` 跨仓库链接。
- `--persistence` 默认 false：**不写 `.codebase-memory/graph.db.zst` 进仓库**，索引由 daemon/缓存持有，仓库 git 干净；要落盘才显式开 `--persistence true`。
- 项目名是路径归一化来的，如 `~/workspace/super-brain` → `home-hatch-workspace-super-brain`；查图用 `--project`，不用 `--repo-path`。
- MCP 服务：裸跑 `codebase-memory-mcp` 即 stdio MCP 服务器；CBM Lens 可视化在 `:9749`（`--ui=true/false`、`--port=N`）。

## 实测记录（2026-12-08，沙箱）

- 索引 `~/workspace/super-brain`（22MB、190 个 Markdown，fast 模式，8.8 秒）：**4593 节点 / 13698 边**，status indexed；10 个文件按设计未索引（PNG 图标、测试文件等），4 个目录排除（.git、tools、vendor）。
- 查询 `search_graph --query "writeback"`：2 条真实命中（`10-Knowledge/Playbooks/元Ai-工作区概览与协作指南.md` 44-45、51-52 行，BM25 模式）。
- `index_status`：ready，同数，doc_links mentions 195；索引后仓库 `git status` 干净，无 `.codebase-memory` 目录。
- 刷新：CLI 建的索引不会自动跟随代码变——`watch` 只对当前 MCP 会话的项目自动同步；CLI 索引改完代码要重跑 `index_repository`。

## 安装（已走通，含坑）

- `install.sh` 事先全文读过（792 行）：只走 HTTPS、强制校验 `checksums.txt` 的 SHA-256、归档成员白名单（仅二进制 + LICENSE + install.sh + THIRD_PARTY_NOTICES.md）、先跑 `--version` 验候选再装。安装命令：`bash install.sh --skip-config --dir <目录>`。
- **坑：二进制拒绝装进组可写目录**。沙箱 `~/.local/bin` 是 2770，报错 `install_dir_group_or_world_writable`；改用 0755 目录解决：`mkdir -p ~/workspace/codebase-memory-mcp/bin && chmod 755 <dir>` 再装。
- `--skip-config` 的含义：只装二进制，**不写任何客户端配置**。45 个客户端面（TRAE、Pi、Claude Code、Codex、Gemini CLI、Cursor、VS Code 等）要接 MCP，得在他家电脑上按客户端跑 `codebase-memory-mcp install`（或手动配 MCP：stdio，命令指到二进制）；Muse、DSH 不在 45 个原生面里——Muse 继续走本地技能蒸馏，DSH 看其 MCP/skill 入口。
- 注意：0.12.1 的 `--help` 里没有 `daemon` 子命令（README 的 `daemon start` 在此版未见），CLI 每次调用会起临时 daemon；别直接抄 README 的 daemon 命令，核实后再用。

## 接口与落点

- 与他的工程直接相关：Super-Brain 知识库、POSE、HLM 三个仓库都值得各建一个索引——Agent 查“这个符号谁在调、这份文档对应哪段代码、改这里会波及谁”时先查图，少读文件、少烧 token；`detect_changes` / `compare_graphs` 做变更影响面；`manage_adr` 把架构决策写进图里持久化。
- 部署归属：沙箱这份随虚拟机更换丢失；长期用推到他家电脑（台式机/笔记本，Trae/DSH）再装一份，同样 `install.sh --skip-config` + 按客户端配 MCP。
- 许可证 MIT，自己用、改、集成均可；二进制约 330MB，磁盘留意。
