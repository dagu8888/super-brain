---
name: moneyprinter_turbo
description: MoneyPrinterTurbo 全自动短视频流水线蒸馏——给一个主题或关键词，LLM 写脚本、拉素材、TTS 配音、生成字幕、配乐、合成、一键发布，全程自动。仓库已核实（146,353★/MIT）。重点是偷它的方法论：阶段拆解、字幕双模式、批量 CLI、增量重渲染、Agent Skill 分发。未安装——装到哪台机器、跑哪个配置，由用户点头。
---

# MoneyPrinterTurbo · 全自动短视频是怎么做的

来源：GitHub 仓库 `harry0703/MoneyPrinterTurbo`（2026-11-29 用户发来「学习沉淀下，看看别人是怎么全自动出视频的」）。仓库已一手核实：**146,353★ / 23,605 forks / MIT / 2024-03-11 建仓 / 1,298 commits / 24 个发行版**。一句话：**给一个主题或关键词，一键出高清短视频**。它不是一个视频模型，而是一条把现成模型和素材拼起来的流水线。

## 全自动流水线（七步）

```
主题/关键词
  → 1. LLM 写脚本（多语言，可改写，可用自定义脚本）
  → 2. 提炼素材搜索词（LLM 从脚本里抽关键词）
  → 3. 拉素材（免费库存 Pexels/Pixabay/Coverr，或 AI 文生视频，或本地素材）
  → 4. TTS 配音（Edge TTS 免费免 Key 起步；也可换云端/克隆音色）
  → 5. 生成字幕（TTS 时间戳快模式 / faster-whisper 准模式）
  → 6. 配乐（随机/预设/本地上传，或 AI 按视频生成）
  → 7. 合成 + 一键发布（TikTok / Instagram / YouTube Shorts，标题文案标签由 LLM 生成）
```

每一步都可替换、都可人工接管：脚本、配音、素材、字幕、配乐每个环节都支持自定义内容。任务进度按阶段显示（脚本→配音→素材下载→片段处理→最终渲染）。

## 关键设计（值得偷的六点）

1. **入口四件套**：AI Agent、WebUI、API、CLI——同一种流水线，四种调用面。WebUI 是 Streamlit；API 是 FastAPI（`:8080/docs`）；CLI 一条命令出片（`uv run python cli.py --video-subject "人工智能如何改变日常生活"`）；Agent 模式是读 `docs/skill/SKILL.md`，Agent 自己装、自己配、自己生成，缺 Key 才问人。
2. **批量模式**：`--batch-file tasks.json`（JSON 数组或 JSONL，最多 100 个任务、1 MiB），CLI 参数作全局默认、每个任务可覆盖；单个任务失败不拦后面的，结束出统一 JSON 汇总。批量出片的正确姿势。
3. **字幕双模式**：`edge`（用 TTS 时间戳，快、不要 GPU，默认）vs `whisper`（本地 faster-whisper 转写，准；large-v3 约 3GB，large-v3-turbo 约 1.6GB）。**这是本条最重要的对照**：edge 模式就是「按配音估算时间」——快但会漂；whisper 模式就是「实测时间对齐」——慢但准。用户的字幕铁律（2026-11-28，实测漂移 56 秒）站在 whisper 这一边。字幕样式：整句/逐词显示、弹簧弹出动画，字体/位置/颜色/大小/描边/背景都可调。
4. **增量重渲染**：独立 CLI 的「本地视频项目」支持场景修改、版本比较、**复用未变更的渲染产物**——只改一句词不用全片重渲。用户的 PAOF/指导灵重烧流程缺的正是这一环。
5. **素材三层**：免费库存（Pexels/Pixabay/Coverr）→ AI 生成（MiniMax H3、Seedance、Wan、WaveSpeed、MuAPI 等，4~15 秒片段，9:16/16:9/1:1）→ 本地上传。片段可调时长、速度、转场、裁剪填满或留边，随机或顺序匹配。LLM 模型支持极广（Kimi/OpenAI/Claude/Gemini/DeepSeek/通义/豆包/Grok/MiniMax/Muse Spark/讯飞/小米等 + OpenRouter/LiteLLM/Ollama 等网关）。
6. **零成本起步路径**：Edge TTS（免费免 Key，支持 `[pause: 2s]` 停顿标签）+ 免费库存素材 + 本地 faster-whisper = 不花钱跑通全流程。付费只在要更好音色、AI 视频素材、发布加速时才出现。

## 部署方式（按需选，尚未安装）

- 最省事：桌面版（macOS ARM64 / Windows x64 / Ubuntu 22.04 官方包）或 Google Colab 一键体验。
- 官方 pip 包叫 **`mpt`**（`python -m pip install mpt`，`mpt webui`），**PyPI 上 `MoneyPrinterTurbo` 这个名字是第三方维护的包，别装错**。
- 源码：Python 3.11+，`uv sync --frozen`；Docker 用 `docker-compose.release.yml` 拉预构建镜像；首次启动按 `config.example.toml` 自动生成 `config.toml`。
- 配置要求：最低 4 核/4GB 内存，推荐 6–8 核/8GB；GPU 非必需，本地转录和批量生成时才明显提速。首次启动自动建 `config.toml`，参数优先级：**命令行显式参数 > config.toml 的 [ui] 保存值 > 内置默认**。
- 生成文件在 `storage/tasks` 下（可用 `MPT_HOME` 改目录）。

## 与用户现有视频工作的关系

- **口播流水线（oral_video_pipeline）是定制线，MPT 是批量工厂**：用户的宣言/讲解视频是代码动画+实测对齐的精品路线，MPT 是库存画面+TTS+字幕的量产路线。两条线不互相替代；MPT 的价值在方法论，不在成片风格。
- **可直接借用的**：阶段拆解与进度显示、批量 CLI（一次排 100 条）、增量重渲染、字幕双模式的取舍、Edge TTS `[pause: 2s]` 停顿标签、Agent Skill 分发模式（`docs/skill/SKILL.md`，与 claude-video 的 watch 技能同款分发法）。
- **不要照搬的**：库存画面风（与用户的代码动画宣言风不符）；字幕 edge 模式（违反字幕铁律）；默认配乐——README 自己承认默认音乐来自 YouTube 视频、「如有侵权，请删除」，商用前必须换掉。
- **与 claude-video/watch 的配合**：MPT 负责「批量生产」，watch（条目 45）负责「看片验收」——生产+验收正好是一对；watch 的 `--timestamps` 点名法可以直接验收 MPT 的成片。

## 诚实标注

- README 前半段大篇幅是赞助商鸣谢（Kimi、火山引擎、APIMart、秘塔等），其中的价格与优惠（如「充值 10% 额度」「0.09 元/秒」）是**厂商宣传口径，未独立验证**，不作为采购依据。
- 作品展示页的示例视频均由 MPT 实际生成（仓库自述），未逐条核验。
- 仓库自带 24 个发行版与桌面包，维护活跃；但任何部署仍需用户点头选机器。
