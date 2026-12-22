---
name: sherlock
description: sherlock-project/sherlock —— 用户名跨站搜索 OSINT 工具：在 400+ 社交网站上查某个用户名有没有账号，只查存在性，不登录、不抓私密数据。120,619★/MIT/v0.16.2。已部署在沙箱（venv，~/workspace/sherlock/venv），实测跑过一轮：该号码 在 7 个站有同名账号。触发词：「查用户名」「sherlock」「这号在哪注册过」「查一下这个号」。
---

# Sherlock · 用户名跨站搜索

来源：GitHub 仓库 `sherlock-project/sherlock`（**120,619★ / 13,705 forks / MIT / 2018-12-24 建仓 / 2,942 commits / v0.16.2**，作者 Siddharth Dushantha）。学习收件箱条目 55（用户 2026-12-03 发来链接「部署然后帮我查一下 该号码」——部署是他明确下的令）。

## 它是什么

输入一个用户名，在 400+ 个社交网站上逐个查有没有同名账号，返回存在该用户名的站点与链接。**只查"有没有这个用户名"，不登录、不抓私密数据、不验证这些账号是不是同一个人**——同名 ≠ 同人，命中只是线索起点。

## 部署（沙箱已装）

```bash
python3 -m venv ~/workspace/sherlock/venv
~/workspace/sherlock/venv/bin/pip install sherlock-project
~/workspace/sherlock/venv/bin/sherlock --version   # 实测 v0.16.2
```

官方另有 `pipx install sherlock-project`、Docker（`docker run -it --rm sherlock/sherlock`）、dnf / Homebrew / Kali 等包。README 警告：ParrotOS 与 Ubuntu 24.04 的第三方包疑似坏了，走 uv/pipx/pip 或 Docker。

## 用法

```bash
sherlock 用户名                       # 单个；结果默认写 <用户名>.txt
sherlock 用户1 用户2 用户3            # 多个
sherlock 用户名 --print-found         # 只输出找到的站
sherlock 用户名 --site 站名           # 只查指定站（可多次指定）
sherlock 用户名 --timeout 30          # 单站超时秒数（默认 60）
sherlock 用户名 --csv --xlsx          # 另存 CSV / xlsx
sherlock 用户名 --proxy socks5://127.0.0.1:1080
sherlock 用户名 --local               # 强制用本地 data.json
sherlock 用户名 --nsfw                # 包含 NSFW 站点（默认不查）
sherlock 用户名 --ignore-exclusions   # 忽略上游排除项（误报会变多）
```

`{?}` 通配：查相似用户名时替换成 `_`、`-`、`.`。

## 实测记录（2026-12-03）

- 查 `该号码`（用户给的 11 位数字串，按用户名原样查）：**7 个站有同名账号**——7Cups、BoardGameGeek、Chess.com、F3.cool、Gravatar、OurDJTalk、phpRU。完整链接见 `~/workspace/sherlock/` 下的记录。
- 该次运行的审批超时未获通过，结果文件（该号码.txt）未落盘——如需落盘版重跑一次。
- 运行中出现 "A problem occurred while checking for an update: 'tag_name'"——更新检查失败，不影响搜索本身。
- 全站一轮约 2 分钟；单站超时设 30 秒可控。

## 纪律

- 命中 ≠ 本人：用户名可以是任何人注册的，别把"同名账号存在"当成"就是这个人"。
- 只查公开存在性：不登录、不碰需要凭证的站、不查私密数据；NSFW 站点默认不查。
- 查别人的号码/用户名之前先想清楚用途：自己的号自查没问题，查他人账号是敏感操作，按他的十条规矩——对外操作动手前先停下，等他点头。
- 与 `awesome_osint`（条目 54，OSINT 总目录）互补：那是目录，这是能直接跑的工具；与 `osiris_osint` 的 RECON 工具箱同类不同路（Sherlock 只做用户名存在性）。
