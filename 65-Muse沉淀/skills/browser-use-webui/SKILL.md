# browser-use/web-ui · 浏览器智能体（网页操作代跑）

> 来源：GitHub 仓库 browser-use/web-ui（16,680★ / MIT / 2025-01-02 建仓）及底层核心库 browser-use/browser-use（122,950★ / MIT / 2024-10-31 建仓）。README、核心库 README、web-ui 的 src/browser/custom_browser.py 源码一手读过。
>
> 用户原话（2026-12-07）：“深度沉淀应用，以后让你代网页操作就不怕被识别成 ai 了”。
>
> 状态：只沉淀成技能，**未部署、未安装、未运行**。部署要他点头。

## 这是什么

两层东西：

- **核心库 browser-use**：让 LLM 在真实浏览器里干活的 Agent 框架。模型 + 一个持久 REPL + 原生 CDP（Chrome DevTools Protocol），模型写 Python，REPL 在真实 Chrome 里执行。不是截图点坐标那套，是直接操作浏览器。
- **web-ui**：套在核心库外面的 Gradio 网页界面，点开浏览器就能给 Agent 下任务、看它操作、看录屏。

## 核心库怎么工作

三条使用路：

1. **托管云**：Browser Use Cloud，$0.06/浏览器小时，含 stealth、验证码处理、住宅代理。新注册（Google/GitHub/Microsoft）送 $1 云额度。
2. **CLI**：`uv tool install browser-use==1.0.11`，再 `browser-use skill install` 注册技能，`browser-use --doctor` 自检。也可以 `browser-use --mcp` 当 MCP 服务器用。
3. **Python 库**：`uv add 'browser-use==1.0.11'` 或 pip 装，`browser-use login` 登录一次保存 key。Agent 写法：`Agent('任务描述').run_sync()`。

**版本铁律（官方原话精神）：必须 pin 精确版本 `browser-use==1.0.11`，绝不用 `>=`**——发版快，API 常变，不 pin 会被坏版本带走。

三种浏览器接法：

| 写法 | 含义 |
| --- | --- |
| `Browser()` | 默认：Browser Use 云端浏览器，跑完就停 |
| `Browser('chromium')` | 全新本地 Chrome，临时 profile，跑完删除；无显示器时是无头模式；可指定 `headless=`、`executable_path=`、`user_data_dir=`（跨次保留的 profile 目录） |
| `Browser('chrome')` | **接管用户已经打开的 Chrome，登录态都在**（需先在 chrome://inspect/#remote-debugging 开一次远程调试） |
| `Browser('chrome', profile='Work')` | 在用户 Chrome 的 `Work` profile 的**临时拷贝**上开新 Chrome（同步关掉）；用户自己的 Chrome 可以一直开着（Windows 除外） |

其他能力：结构化输出（`output_model_schema`）、文件上传下载（下载物落在 `agent.workspace/downloads`）、敏感信息（`sensitive_data={'password': '...'}`，模型用 `type_secret` 输入，日志里显示为 `<secret:password>`）、域名白名单/黑名单、任务间保持同一页（`Browser(keep_alive=True)` + `add_new_task`）、自定义工具（`@tools.action`）、超快模式（`mode='ultrafast'`，按无障碍树 id 操作）。每次运行后还有一个 **Judge** 环节：同一模型对照任务复核，`result.judgement` 里有 `success`、`failure_reason`、`bot_block_or_captcha_detected`、`gotchas`（给下次的经验）。

## web-ui 有什么

- **多 LLM 支持**：Google、OpenAI、Azure OpenAI、Anthropic、DeepSeek、Ollama 等。
- **Use Own Browser（关键）**：`BROWSER_PATH` 指向自己的 Chrome 可执行文件，`BROWSER_USER_DATA` 指向自己的 Chrome 用户数据目录——**用自己的浏览器和登录态，不用重新登录**。用这个功能时先关掉所有 Chrome 窗口，并在非 Chrome 浏览器（Firefox/Edge）里打开 WebUI。
- **任务间保持浏览器打开**：持久会话，能看到 AI 操作的完整历史和状态。
- **高清录屏**：操作过程可录像回看。

## 反识别（stealth）是怎么回事

网站认自动化，主要看这几类信号：`navigator.webdriver` 为真、缺 Chrome 插件和运行对象、整齐划一的视口尺寸（如 1920x1080）、所有会话同一 User-Agent、点击/打字速度非人。

stealth 的做法是**在页面代码运行之前注入 JS，把这些值改成像人类的样子**：藏掉 `webdriver` 标志、伪造 plugins/languages/permissions、去掉自动化特征。核心库层面还会在启动参数里关掉 `AutomationControlled`（`disable_blink_features='AutomationControlled'`）。

**但只关 AutomationControlled 一个不够**：想过 canvas 指纹类检测，还要 `headless=False` 或直接用真人浏览器模式。无头模式在 Windows 上比 Linux/Mac 更容易被识破（GPU 检测差异）。

官方云端栈（**厂商口径，必须当厂商说法看**）：定制 Chromium fork + Firecracker 微虚拟机 + 定制 Linux 内核，指纹（Canvas、WebGL、字体、navigator 等）在源码层随机化，不是 JS 注入补丁，所以检测系统看不出补丁痕迹；称过 CreepJS、BrowserLeaks 等指纹检测。官方 Stealth Benchmark 数据（厂商口径）：普通无头 Chromium 只得 2%，有界面 Chromium 得 50%，重建后的云端栈称达 81%，且称可过 Cloudflare、DataDome、Kasada、Akamai、PerimeterX、Shape。官方自己也承认：今天有用的招，明天可能就失效；JS 补丁、stealth 插件、CDP 技巧都已被识别，只是反爬厂商还没动手封。

web-ui 的 `src/browser/custom_browser.py`（源码一手读过）：`_setup_builtin_browser` 的 docstring 明确写着 "Sets up and returns a Playwright Browser instance with anti-detection measures"；启动参数组合了 CHROME_ARGS、CHROME_HEADLESS_ARGS、CHROME_DOCKER_ARGS、CHROME_DETERMINISTIC_RENDERING_ARGS、CHROME_DISABLE_SECURITY_ARGS；无头模式固定 1920x1080；支持 proxy 配置和远程调试端口。

## 诚实边界（重点，照着念）

- **stealth 只能降低被识别率，绝不保证过检测。** 任何"用了就不怕被识别"的说法都是假的。
- **Turnstile/验证码仍可能要真人点。** 2026-12-06 我们在 cliproxy.com 注册时，云端浏览器反复过不了 Cloudflare Turnstile，最后是用户自己在手机上注册的。Judge 的 `bot_block_or_captcha_detected` 就是为这种事准备的。
- **最强的实际反识别组合是：他自己的电脑 + 自己的 Chrome profile + 自己的住宅 IP。** 云端机房浏览器是最弱的一环——机房 IP + 无头 + 新 profile，三重可疑。
- 检测是军备竞赛：今天能过的组合，明天可能就被封；不要把任何一套配置当成永久通行证。
- stealth 插件会加延迟和开销（约 200–500ms），只在目标站真有反爬时开；自己拥有的站、内部环境、明确允许自动化的 API 不用开。

## 安装方法（只记方法，不执行）

本地安装：

```
git clone https://github.com/browser-use/web-ui.git
cd web-ui
uv venv --python 3.11
source .venv/bin/activate
uv pip install -r requirements.txt
playwright install --with-deps
cp .env.example .env        # 在 .env 里填 API key 等配置
python webui.py --ip 127.0.0.1 --port 7788
```

打开 http://127.0.0.1:7788 使用。

Docker 安装：

```
git clone https://github.com/browser-use/web-ui.git
cd web-ui
cp .env.example .env
docker compose up --build
```

Web UI 在 http://localhost:7788；VNC 看浏览器实时操作在 http://localhost:6080/vnc.html，默认 VNC 密码 `youvncpassword`，`.env` 里 `VNC_PASSWORD` 可改。ARM64（苹果 Silicon）用 `TARGETPLATFORM=linux/arm64 docker compose up --build`。

## 安全注意

- 敏感信息走 `sensitive_data`，不要写进任务文本里。
- `Browser('chromium')` 和 `Browser('chrome', profile=...)` 会在 127.0.0.1 上开一个**无鉴权的 CDP 调试端口**，同一台机器的其他本地用户能连上这个浏览器和它的登录态。共享机器上用容器或云端浏览器。
- 遥测是匿名的使用统计，可关：`ANONYMIZED_TELEMETRY=false` 或 `browser-use telemetry disable`。
- 云端浏览器默认会把交互 live-view 链接打到 stderr，**有链接的人就能控制那个浏览器**，`Browser(live_view=False)` 可关。

## 对他的落点

- **部署目标是他的笔记本（经 DSH/Trae），用他自己的 Chrome 和 IP 跑微博/闲鱼/抖音等网页操作**——这是他 2026-12-07 刚提的微博日更（直接运营、日更、不用问）最稳的路子：Agent 在他自己的 Chrome 里发微博，登录态、IP、指纹都是他本人的，比云端浏览器可信得多。
- 但现在只沉淀技能，**不部署**。部署要他点头，装到哪台机器、用什么模型 key，都要他定。
- 他现在微博还没有浏览器代运营的凭证交接：微博账号登录态在他手机/电脑的 Chrome 里，部署时走 Use Own Browser（BROWSER_PATH + BROWSER_USER_DATA）接管，不在他手机上另起登录。
- 注意：Muse 云端沙箱不是这套东西的家——沙箱没 GPU 也没常驻桌面，web-ui 的主场是他的笔记本。
