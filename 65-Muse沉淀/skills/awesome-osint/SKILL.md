---
name: awesome_osint
description: jivoi/awesome-osint —— 开源情报（OSINT）工具与资源总目录索引：约 75 类、1,350+ 条目，按任务查工具。31,552★。只做索引，不装任何东西；红线条目已排除。触发词：「OSINT」「查一个人」「查个账号」「查公司」「图片溯源」「海事」「泄露查询」。
---

# jivoi/awesome-osint · OSINT 总目录索引

来源：GitHub 仓库 `jivoi/awesome-osint`（**31,552★ / 4,400 forks / 1,598 commits / 2016-11-30 建仓**；协议栏显示 NOASSERTION，仓内有 LICENSE.txt）。学习收件箱条目 54（用户 2026-12-03 发来「好东西」）。README 约 3,605 行、约 1,350 个条目，2026-12-03 分六段一手读完。

## 它是什么

一个链接清单，不是工具：把公开情报（OSINT）能用的搜索引擎、查询站、取证工具、数据库按任务分了约 75 类。查「某个任务该用什么工具」时先翻这份索引，再决定用哪一个；清单本身不装、不跑、不收任何账号。

## 分类全图（按原清单结构，我的话归纳）

- **通用搜索**：综合搜索、Google Dorks、国家搜索引擎、元搜索、隐私搜索、专业搜索、暗网搜索、视觉搜索、相似站点、文档幻灯片搜索、文件搜索、粘贴板、代码搜索。
- **人**：用户名核查（一个用户名查几百个站）、人物调查、邮箱查询、电话查询、车辆查询、专家查询。
- **组织**：公司调查、招聘信息、问答站、域名与 IP 调查、关键词发现、网站历史与存档。
- **社媒**：X、Facebook、Instagram、TikTok、Pinterest、Reddit、VK、WhatsApp、Tumblr、LinkedIn、Telegram、Steam、GitHub；另有实时搜索与社媒通用工具、博客搜索、论坛搜索。
- **媒体取证**：图片搜索、图片分析（EXIF、篡改检测、C2PA 凭证）、视频搜索与工具、地理空间与制图、学术与灰色文献。
- **情报**：新闻、新闻发现、事实核查、数据与统计、网络监控、威胁行为体搜索、实时网络威胁地图、威胁情报。
- **基础设施**：浏览器、离线浏览、VPN、信息图与可视化、社交网络分析、隐私与加密工具、DNS。
- **专项**：Agent 与 LLM OSINT 工具、海事、游戏平台、音乐流媒体、OSINT 视频/博客/RSS、其他资源、相关清单。

## 与他最相关的精选（按他的线挑的）

| 他的线 | 该翻的类 | 首选 |
|---|---|---|
| X 情报、看帖 | 社媒 · X | Twitter 高级搜索、TwexAPI（免登录看公开主页与帖子）、Xquik（实时推文/用户/互动数据）、TweetAPI（用户名查 ID） |
| OSIRIS 的搭档 | 海事 | VesselFinder（实时 AIS 船位）、PortInsight.io（七大港锚地等待时间，免费）、Phantom Tide（船+空域+卫星跨域看板）、Logibook（港口贸易参考） |
| OSIRIS 的缺口 | Agent 与 LLM OSINT | **该节是空的，只有占位行**——OSIRIS（条目 49）正好补这一节；清单本身没覆盖 Agent 这一代工具 |
| FDE 客户调研 | 公司调查、域名与 IP | EDGAR（美股财报）、CrunchBase、govint（美国政府记录一键出档案）、capitol-cli（议员股票交易）、Amass / dnsx / Subhunt（子域名）、WayTrace（域名历史：邮箱、子域、泄露 key，按时间排） |
| 事实核查 | 图片分析、图片搜索、视频、地理空间 | Forensically、FotoForensics、ExifTool、ChronoVerify（C2PA 凭证校验）、TinEye、Google Lens、Yandex 图片、Filmot（搜 YouTube 字幕）、GeoSpy / GeoInfer（照片定位）、Liveuamap（冲突地图） |
| 查自己有没有泄露 | 数据泄露查询、邮箱查询 | **只用 Have I Been Pwned 查自己的邮箱**；其余泄露库见红线 |
| 新闻雷达 | 新闻、RSS | Bellingcat、Krebs on Security、Citizen Lab、SANS 风暴中心、EUvsDisinfo |
| 闲鱼店情报 | 用户名核查、邮箱查询 | 一个用户名/邮箱横查多个平台是否注册（只查公开注册信息，不碰密码与私密内容） |

## 红线——清单里有、但他不用的条目

- **绕检测/绕封禁**：DorkEye（卖点是绕验证码与封禁）、AtDork（绕 IP 封禁与限速）、Parse Everything（反爬绕过引擎）、Facebook Friend List Scraper（号称不被限速）——与他不搞规避的纪律冲突，一律不用。
- **看私密内容**：InstagramPrivSniffer（免登录看私密账号媒体）——绕过对方的隐私设置，不用。
- **人脸识别找人**：FaceCheck.ID、PimEyes、Lenso.ai、Faceagle、Search4faces、Surfface——用照片反查一个人是谁，不做。
- **实时追踪他人**：Telegram 的 CCTV 机器人（50–100 米实时定位他人）——不做。
- **泄露密码**：PasswordSearch 机器人（查某邮箱的泄露密码）、DeHashed / LeakCheck / InfoStealers / h8mail / StealSeek 等泄露库——**只许查自己的暴露情况**（HIBP 模式），绝不拿别人的账号密码；haveibeenzuckered（Facebook 泄露库查手机号）同样只查自己的号。
- **指纹伪装**：Spoof Me（伪装浏览器指纹）——不用。

## 使用纪律

- 先查索引、再验工具：清单自 2016 年由社区维护，很多链接会过期、很多条目是美国中心或付费增值（写明 Limited free / premium upsell 的先看免费额度）；用之前先确认该工具现在还能打开、免费额度够不够。
- 公开来源 only：只查公开信息，不登录他人账号、不买数据、不绕平台限制。
- 与 OSIRIS（条目 49）分工：OSIRIS 是一个现成的实时看板，拿来直接看；这份清单是「要查某类东西时该找什么工具」的总目录。
