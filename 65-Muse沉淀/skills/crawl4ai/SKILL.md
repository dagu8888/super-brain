---
name: crawl4ai
description: Crawl4AI —— LLM 友好的开源网络爬虫/抓取器：网页变干净 Markdown、结构化 JSON 抽取、深爬、浏览器控制。仓库已核实（88,295★/Apache-2.0/最新 v0.9.6）。两种形态：云端 API（免费 key 每月 1,000 credits、免卡）与自托管库（pip 安装，Playwright 驱动真浏览器）。未部署：用户 2026-12-02 要求只沉淀成技能、不部署、不跑；需要时按技能现装现用。适合：学习收件箱的链接抓取、FDE 客户公开资料整理、Xianyu/机会雷达的公开页面监测、RAG 知识库的网页入料。
---

# Crawl4AI · 网页变 LLM 能读的 Markdown

来源：GitHub 仓库 `unclecode/crawl4ai`（2026-12-02 用户发来「沉淀学习部署」）。仓库已一手核实：**88,295★ / 9,220 forks / Apache-2.0 / 2024-05-09 建仓 / 1,922 commits / 24 个发行版 / 最新 v0.9.6（2026-11-20）**。一句话：**把网页变成 LLM 读得舒服的干净 Markdown，或按 schema 抽成结构化 JSON**。作者自述：2023 年需要网页转 Markdown，现成方案要账号、token 还贵还难用，一怒之下几天写出了它。

## 两种形态（先选边）

| 形态 | 谁跑浏览器 | 价格 | 适合 |
|---|---|---|---|
| **Crawl4AI Cloud**（托管 API，`https://api.crawl4ai.com`） | 他们跑 | 免费 key 每月 **1,000 credits**，免卡；超出后按量（$10 起的套餐） | 不想装浏览器、要搜索/SERP/答案接口、要 MCP 一行接入 |
| **Library**（自托管，`pip install -U crawl4ai`） | 你在自己 Python 进程里跑 | 免费，Apache-2.0；你出机器 | 沙箱/台式机常驻抓取、批量、定制流程 |
| **自己的 Docker 服务器** | 你在 Docker 里跑 | 免费；你出托管 | 给 Agent 提供统一抓取服务（REST + MCP + 面板） |

云端独有：`/search`（免浏览器的网页搜索）、`/serp`（Google 结果页当数据，Beta）、`/answer`（直接给答案，试验性）、不用自己 LLM key 的 `/extract`、JS 重页与 bot 墙自动处理。库里没有这些——自托管遇到 bot 墙要自己调设置与代理。

## 库的核心能力

- **Markdown 生成**：干净 Markdown（标题、列表、表格、代码块）；**Fit Markdown** 用过滤器去掉菜单、页脚等废话（`PruningContentFilterLXML`、`BM25ContentFilter` 按查询过滤、`LLMContentFilter`）；链接变成编号引用列表；可插自定义 Markdown 生成器。
- **结构化抽取**：不用 LLM 的快路线——CSS/XPath/Regex schema（`JsonCssExtractionStrategy` 等）；`generate_schema` 描述一次就写出可复用的 schema；LLM 抽取走任意提供方（LiteLLM 兼容）进 typed JSON schema；长页分块（主题/正则/句子）+ 余弦相似度找相关块。
- **浏览器控制**：持久 profile（保存登录、cookie、设置）、CDP 连远程浏览器、会话保持多步抓取、代理（含认证与轮换）、隐身模式（`enable_stealth` + undetected-browser 适配）、Chromium/Firefox/WebKit、请求头/cookie/UA/视口全控。
- **爬取**：深爬 BFS/DFS/best-first，长爬可断点续爬（`resume_state`）；**AdaptiveCrawler** 学到够回答问题就停；`AsyncUrlSeeder`（sitemap、Common Crawl）+ `DomainMapper` 发现 URL；动态页跑 JS、等元素、全页滚动（无限滚动、懒加载图片）；截图与 PDF；图片/音频/视频/srcset/内外链/iframe/元数据；`raw:` 与 `file://`；每步 hook；缓存；`arun_many` 内存自适应并发。
- **Docker 服务器**：默认安全——每个端点都要你自己的 `CRAWL4AI_API_TOKEN`（没 token 只在容器内响应）；REST 端点 `/md`、`/html`、`/crawl`、`/crawl/stream`、`/screenshot`、`/pdf`、`/execute_js`；MCP 接 Claude Code 等 Agent；监控面板与 playground 在 `:11235/dashboard` 与 `:11235/playground`；AMD64 与 ARM64 镜像。

## 最简用法

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://news.ycombinator.com")
        print(result.markdown)

asyncio.run(main())
```

```bash
pip install -U crawl4ai
crawl4ai-setup        # 装浏览器，一次
crawl4ai-doctor       # 检查安装

# 命令行 crwl：页面变 Markdown / 深爬 / 问问题（问问题要 LLM key：crwl config）
crwl https://news.ycombinator.com -o markdown
crwl https://docs.crawl4ai.com --deep-crawl bfs --max-pages 10
crwl https://www.example.com/products -q "Extract all product prices"
```

云端一行接入（要先拿免费 key，`CRAWL4AI_KEY`）：

```bash
curl -s https://api.crawl4ai.com/scrape -H "Authorization: Bearer $CRAWL4AI_KEY" \
  -H "Content-Type: application/json" -d '{"url": "https://news.ycombinator.com"}'

# MCP 接 Claude Code：
claude mcp add --transport http crawl4ai https://api.crawl4ai.com/mcp \
  --header "Authorization: Bearer $CRAWL4AI_KEY"
```

## 许可证与署名

- **Apache-2.0**，可商用。项目方在 README 里要求使用时加署名（badge 或一行文字 "This project uses Crawl4AI (github.com/unclecode/crawl4ai) for web data extraction"）——这是项目方的要求，不是 Apache-2.0 本身的强制条款；对外交付物按此办最稳妥。

## 与用户现有工作的接口

- **学习收件箱的抓取层**：以前读链接靠 browser.open/访客路线；Crawl4AI 是可编程、可批量的替代——X 文章、GitHub README、厂商文档、Douyin/Xiaohongshu 公开页都能先抓成 Markdown 再蒸馏。注意：只抓公开内容；登录后内容走持久 profile 时，账号是用户自己的，操作要经他点头。
- **FDE**：客户官网、招股书、公开报道批量抓取 → 行业包的资料层；结构化抽取（CSS schema）适合固定格式的公开数据页。
- **机会雷达 / Xianyu**：公开页面监测（价格、榜单、竞品上新）可用深爬 + 缓存做增量巡检；但频率要守人速、守对方 robots.txt，别把抓取变成骚扰。
- **RAG/知识库**：Super-Brain 知识库的网页入料——Markdown 直供 Obsidian；配合 chunking + cosine 做检索前处理。
- **与 no_login_link_reading 的关系**：访客路线是「读一条链接」的轻办法；Crawl4AI 是「系统化抓一批页面」的重办法。轻的先走，批量与结构化再上 Crawl4AI。
- **部署状态（未部署，用户要求只沉淀）**：2026-12-02 用户明确「只沉淀成 skill，不部署、不跑」，沙箱部署中途叫停，半成品虚拟环境（852MB）同日删除。本技能只保留用法与知识，需要时按「最简用法」一节现装现用（`pip install -U crawl4ai` + `crawl4ai-setup`）。云端免费 key 未申请（需用户自己注册，免卡，每月 1,000 credits）。Docker 服务器版未部署。
- **诚实标注**：88,295★ 是 2026-12-02 实测；条目 32 首次点名时是 87,582★。云端免费额度与价格以官网为准，README 数字未逐项复核。
