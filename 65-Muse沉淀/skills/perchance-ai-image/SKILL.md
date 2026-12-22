# perchance_ai_image — Perchance AI 文生图生成器

免费、免注册、号称无限量的网页文生图工具。学习收件箱条目 60（2026-12-08，用户发来「记住这个工具」）。

## 是什么

- 地址：https://perchance.org/ai-text-to-image-generator
- 页面标题自称：AI Image Generator (free, no sign-up, unlimited)。
- 不用注册、不用登录即可用；生成在服务器 GPU 上跑，成本靠广告支撑（未登录用户会看到广告）。
- 由 text-to-image-plugin 驱动；主页面没有点名具体模型（没写 Stable Diffusion、SDXL 之类），插件页称模型会随时间升级，同一 seed+提示词在升级后出图可能变化。

## 用法

1. Description 文本框写描述（占位示例：alien civilization thriving on an undiscovered planet）。
2. Art Style 下拉选风格，共 79 项，默认 Painted Anime，另有 No style。
3. 点 ✨ generate 生成。

风格覆盖：照片类（Casual Photo、Cinematic、Professional Photo、1920s–1990s Photo、Cursed Photo）、绘画类（Digital Painting、Concept Art、Painterly、Oil Painting 系列、Watercolor、Pencil、Crayon Drawing）、动漫类（Anime、Drawn Anime、Anime Screencap、Cute Anime、Soft Anime、Manga、Vintage Anime、50s Infomercial Anime）、奇幻类（Fantasy Painting、Fantasy Landscape、Fantasy Portrait、Fantasy World Map、Fantasy City Map、Old World Map）、漫画类（Vintage Comic、Franco-Belgian Comic、Tintin Comic）、迪士尼/宝可梦类（3D/2D Disney Character、Disney Sketch、3D/Painted/2D Pokemon）、图标类（3D Isometric Icon、Flat Style Icon/Logo、Game Art Icon、Digital Painting Icon、Concept Art Icon、Cute 3D Icon 等）、其他（Studio Ghibli、Pixel Art、Medieval、Claymation、Cartoon、Tattoo Design、MTG Card、YuGiOh Art、Waifu、Furry 系列、Cute Figurine、3D Emoji 等）。

## 提示词技巧（页面信息图标所写）

- `{blue|red|green}`：每张图随机选一个词。
- 方括号或双括号包住文字：让 AI 更关注那部分内容。
- 点图片上的 info 图标：查看生成时实际使用的提示词。
- 文本框旁三个按钮：骰子（随机）、大脑（ai-text-plugin 辅助写提示词）、加号。

## 限制（以页面所写为准）

- 标题称 unlimited，但插件页承认存在配额机制（提到 quota_exceeded 错误码），没有给出每日具体数字。
- 每用户同一时间只能有少量并发服务器请求，一页图片多时会排队。
- 分辨率（插件页）：768x768、512x512、512x768、768x512。
- 下载：生成后鼠标悬停图片出现按钮，菜单里有下载图片、保存到画廊、打开画廊；图片默认不存服务器，除非用户明确保存到画廊。

## 内容规则（插件页原文要点）

- 主页面没有列出禁止内容清单。
- 插件页称：提示词含不适宜内容时，模型可能返回成人主题结果；建议用 negativePrompt 加入 NSFW、nudity 等词降低意外出现成人内容的概率，必要时在提示词中加 fully clothed。
- 画廊另有 contentFilter（g / pg13）选项及封禁用户/提示词短语的管理功能。

## 大古老师的用法

- 2026-12-08 晚他再次强调：以后做图片可以白嫖它——默认免费出图路线之一。

- 免费出图：营地海报、闲鱼封面、公众号配图、头像候选都可先拿它试手，不花钱、不用注册。
- 出图后下载保存到本地再用；不要指望它长期存图（默认不存服务器）。
- “无限量”是页面自称，实际有未公开的配额机制；批量出图时少量并发、排队等它慢慢出。
- 不要拿它绕过滤、也不要把它当成人内容生成器——这是个正经的免费出图工具，按上面插件页的建议写提示词即可。

## 核实记录

- 2026-12-08 浏览器一手读页核实（browser.open 取不到文本，改走浏览器实读；只读、未生成图片、未注册、未点付费/注册按钮）。
- 未部署：纯网页工具，无需安装；沙箱/家电脑都不用装。
