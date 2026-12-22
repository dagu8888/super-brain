---
name: free_api_toolkit
description: 免费开放接口工具箱（2026-11-20 逐项实测）— 加密货币行情 OKX/Coinbase/Gate 公开接口、港A行情新浪 hq.sinajs.cn（须带 Referer、GBK 解码、沪深港字段各不同）、读 X 单帖与长文 FxTwitter（两种 URL 都通，Article 全文在 JSON 的 article.content.blocks 里）、网页转 Markdown（Jina Reader 前缀法 / Crawl4AI 本地库）、yt-dlp 音视频与字幕下载、维基百科摘要/全文/检索与 Wikidata SPARQL。含每项实测状态、对原始清单的纠正与使用纪律；需要实时行情、读 X、抓网页转 MD、下载音视频、查维基时调用。
---

# 免费开放接口工具箱

> 来源：用户 2026-11-20 发来的接口清单（学习收件箱条目 32）。清单里的地址多被截断，Muse 已补全并**逐项实测**（2026-11-20 本机出口直连）。每项标注实测状态；清单有三处错误/存疑，已纠正并写在对应条目里。全部接口免 Key（可选增值除外），但「免费」= 无 SLA：无可用性承诺、有限频、随时可变。

## 一、加密货币实时行情（三家已验通）

2026-11-20 实测同一时刻三家 BTC 报价互相吻合（约 $61,800），数据为真。

- **OKX**：`GET https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT` → JSON，`code:"0"`，`data[0].last` 最新价，另有 askPx/bidPx/open24h/high24h/low24h/vol24h，`ts` 为毫秒时间戳。K 线：`/api/v5/market/candles?instId=BTC-USDT&bar=1H&limit=100`。
- **Coinbase**：`GET https://api.exchange.coinbase.com/products/BTC-USD/ticker` → price/bid/ask/volume/time(ISO)。**必须带 User-Agent**，无 UA 会被拒。
- **Gate**：`GET https://api.gateio.ws/api/v4/spot/tickers?currency_pair=BTC_USDT` → 数组，last/change_percentage/high_24h/low_24h/base_volume 等。

纪律：公开接口只给行情，**交易下单需要密钥，不在此列**；决策前至少两家交叉核对，并看返回时间戳判断新鲜度；各家有限频，别高频轮询（与本体系反高频轮询纪律一致）。

## 二、港 A 行情 · 新浪（已验通，非官方接口）

- `GET https://hq.sinajs.cn/list=sh600519,sz000001,hk00700`（可多代码逗号拼接），**必须带请求头 `Referer: https://finance.sina.com.cn`**，缺了返回 403。响应是 **GBK 编码**的逗号分隔文本（`var hq_str_sh600519="..."`），先转码再切字段。
- **字段表按市场分开，不可共用一个解析器**（实测样本）：
  - A 股：0 名称 / 1 今开 / 2 昨收 / 3 现价 / 4 最高 / 5 最低 / 6 竞买 / 7 竞卖 / 8 成交量(股) / 9 成交额 / 10–29 五档盘口 / 30 日期 / 31 时间。
  - 港股：字段更少且顺序不同（英文名、中文名、今开、昨收、最高、最低、现价、涨跌额、涨跌幅、买、卖、成交额、成交量……日期时间在尾部）。
- 这是非官方未公开接口：无文档、无 SLA，随时可能改格式或停用；非交易时段返回的是最后收盘数据，用日期/时间字段验新鲜度，别当实时。

## 三、读 X（推特）· FxTwitter（已验通，纠正清单一处错误）

- `GET https://api.fxtwitter.com/{作者名}/status/{帖子ID}` 或 `GET https://api.fxtwitter.com/status/{帖子ID}` —— **两种都通**（2026-11-20 实测均返回 200 JSON）。字段：tweet.text、author、created_at、likes、retweets、views 等。
- **纠正**：原清单说「长文 Article 仍被登录墙挡住」——不对。Article 型帖子的 JSON 里有 `tweet.article` 字段，`article.content.blocks` 就是全文分块（实测一篇真长文返回 72 个 block），标题在 `article.title`。这正是 `no_login_link_reading` 技能的访客路线本体：X 链接先走它，读不到再请 Grok Bot 代读，真浏览器垫底。
- 注意：这是第三方代理服务，可用性不保证，且你查的帖子 ID 会经过对方服务器——只查公开帖，别拿它查任何私密内容。
- **VxTwitter 未验通**：清单给的 `api.vxtwitter.com/Twitter/status/{id}` 与 `api.vxtwitter.com/{作者}/status/{id}` 两种写法 2026-11-20 实测均返回空。别依赖它，用前先复测。

## 四、网页转 Markdown（喂 AI 阅读）

- **Jina Reader（零安装）**：`GET https://r.jina.ai/{完整目标网址}`（如 `https://r.jina.ai/https://example.com`）→ 干净 Markdown。实测状态：服务真实存在，但免 Key 档按 IP 限频——2026-11-20 本沙盒共享出口 IP 被回 **429 Per IP rate limit exceeded**。自有网络下通常可用；被限频就等或换 Crawl4AI。注意目标网址会经过 Jina 的服务器，登录态/私密页面不要走它。
- **Crawl4AI（本地库，已核仓库）**：`unclecode/crawl4ai`，87.6k★ / Apache-2.0。`pip install crawl4ai` 后跑一次 `crawl4ai-setup`（装浏览器），代码里 `AsyncWebCrawler().arun(url)` 取 `.markdown`；能处理 JS 渲染页、可整站深爬，比 Jina 重但全在本地、不经第三方。它另有云端 API（免费 Key 每月 1000 credits），免费路线是本地库自托管。爬取遵守目标站 robots 与条款、低频。

## 五、音视频下载 · yt-dlp（已核仓库）

`yt-dlp/yt-dlp`，209k★ / Unlicense，支持上千站点。`pip install yt-dlp`（或官方独立二进制）。常用：`-F <url>` 列格式、`-f <id>` 选格式、`-x --audio-format mp3` 只取音频、`--write-subs --write-auto-subs --sub-langs "zh.*,en.*"` 抓字幕、`--skip-download` 只取元数据/字幕。站点改版导致失效是常态，先升级 yt-dlp 再报故障。

**权利纪律**：只下载用户自有、已获授权或公有领域/CC 授权的内容；平台条款与版权优先于工具能力。

## 六、维基百科 / Wikidata

- **摘要（已验通）**：`GET https://zh.wikipedia.org/api/rest_v1/page/summary/{词条名}`（URL 编码）→ `extract` 字段即摘要，另有缩略图与 Wikidata 条目 ID。
- **全文/检索（已验通）**：`GET https://zh.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&titles={词条名}&format=json` 取纯文本全文；检索用 `generator=search&gsrsearch={关键词}` 组合。
- **Wikidata SPARQL（本轮未验通）**：端点 `https://query.wikidata.org/sparql`，GET/POST 带 `query` 参数与 `format=json`，且**必须带写明用途的 User-Agent**（Wikidata 对 UA 要求严）；复杂查询易超时，务必小 LIMIT。2026-11-20 本轮实测未跑完（调用授权超时未完成），按未验通登记——真正要用时先复测再依赖。

## 通用纪律

- 一律带正常 User-Agent；尊重各家限频、做好缓存，数据不变就不重复拉。
- 引用行情/数据前先看返回里的时间戳，过期数据不冒充实时。
- 第三方代理（FxTwitter、Jina）会看见你的请求：不经它们传私密 URL、令牌或内部地址。
- 本技能只登记「读」接口；任何写操作、交易、发帖都不在这些免费接口的范围内。
