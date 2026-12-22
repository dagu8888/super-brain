---
name: security_best_practices
description: 按语言与框架做安全最佳实践评审（适配自 OpenAI 官方 security-best-practices）：识别技术栈、加载对应框架参考、安全默认写代码、被动发现严重问题、按严重度出报告、逐个修复。覆盖 Python（Flask/FastAPI/Django）、JS/TS（React/Vue/Next.js/Express/jQuery/通用前端）、Go 后端。触发词：「安全评审」「查漏洞」「安全报告」。
---

# 安全最佳实践评审

来源：OpenAI 官方 `security-best-practices`（openai/skills 的 .curated，Apache-2.0），学习收件箱条目 62 适配。方法蒸馏、自己的话；10 份框架参考不整包搬运，需要时从上游仓库按路径取（见文末索引）。

## 流程

1. **识别全部语言与框架**：先看仓库证据再下结论，前后端都要认（Web 应用两边都查）。
2. **加载匹配的参考**：文件名形态 `<语言>-<框架>-<层>-security.md`，另查 `<语言>-general-<层>-security.md`。只加载相关的；无匹配参考时用已知最佳实践，并在报告里明说「无具体参考」。
3. **三种工作模式**：
   - 安全默认写新代码（主模式）；
   - 干活时被动发现：只标最大影响的问题，不打断主线；
   - 他明确要报告时：出完整报告，按严重度分节，每条带编号，严重项附一句话影响说明，引用代码带行号；报告写成 Markdown 文件并告知路径，再口头摘要。
4. **修复纪律**：报告先给他看、他点头再修；一次修一条；注释写清依据哪条实践、为什么危险；先想回归影响——不安全的代码常被别处依赖，宁可想透再改，不要拍脑袋补丁；跟随项目既有的提交与测试流程，不把无关修复塞一个提交。

## 覆盖与例外

- 项目文档或他的指令明确要绕过某条实践时，照办不硬顶；可建议把绕过理由写进项目文档，免得下次再吵。
- TLS 分寸：开发环境常无 TLS 或靠外部代理，不要把「没 TLS」当漏洞报；secure cookie 只在真走 TLS 时设，否则本地直接坏；不推荐 HSTS——不懂全貌时它能造成大面积锁死。

## 通用一条

对外暴露的资源 ID 不要用自增小整数，用 UUID4 或随机长串——防人猜 ID、防人数出你的资源量。

## 框架参考索引（上游路径，按需取）

仓库 `openai/skills`，目录 `skills/.curated/security-best-practices/references/`：
python-flask / python-fastapi / python-django（web-server）、javascript-typescript-react / -vue / -nextjs（web-server）/ javascript-jquery / javascript-general（web-frontend）、javascript-express（web-server）、golang-general-backend。取用前读原文，不凭记忆转述细节。

## 与他的资产的关系

FDE 客户系统交付前的安全关：与 `security_threat_model`（先建模找攻击面）配对——先威胁建模定优先级，再用本技能按框架逐项查。Super-Brain 网关、闲鱼店铺相关代码同理。
