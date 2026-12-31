# 抖音评论助手 · Douyin Comment Assistant

> [!IMPORTANT]
> **每次打开程序后，请先按提示点击「暂停 / 重选作品」，再开始使用。** 这是已知的启动问题，本版保留此操作。<br>
> **Every time you launch the app, click “暂停 / 重选作品” (Pause / reselect posts) before you start.** This is a workaround for a known startup issue.

[中文说明](#中文说明) · [English](#english) · [项目对比 / Comparison](#comparison) · [安装 / Setup](#setup) · [MIT](LICENSE)

### v1.0.0 · [下载 Windows 程序 / Windows download](https://github.com/Heliosmu/douyin-comment-assistant/releases/tag/v1.0.0) · [更新日志 / Changelog](CHANGELOG.md)

本版支持监测期间切换 Edge 前后台。超长回答按 200 字符和 400 字节双重上限截取。**自动回复开启后，模型输出命中过滤时会公开发送固定提示。**

Switch Edge visibility between rounds. Long replies are capped at 200 characters and 400 bytes. **Auto-reply mode posts a fixed public notice when a generated draft triggers the sensitive content or contact filter.**

## 中文说明

这是一个面向抖音创作者的 Windows 桌面助手。选择自己的 1–4 个作品后，助手通过后台 Edge 定期查看创作者中心，用所选模型回复新留言，并判断楼中楼里的下一条消息是不是发给作者的。界面为中文，独立运行无需安装影刀。项目与抖音官方无隶属关系。

**什么时候会回复？** 假设小林在你的作品下留言「可以写首诗吗」，你问「想写哪个季节」，小林点你的评论回复「冬季」。这条追问有独立的评论 ID，助手会按账号取回此前对话，再生成回复。如果小林转而回复另一位观众，助手会跳过，即使两条消息在同一个楼层。

| 评论场景 | 程序行为 |
|---|---|
| 观众直接留言 | 检查时间、去重、频率和内容后决定是否回复 |
| 观众在楼中楼明确回复作者 | 对照被回复账号 ID 与作者 ID，单独处理这条跟帖 |
| 观众互聊、作者自评、跟帖对象不清楚 | 跳过，不凭昵称猜测 |
| 同一账号跨作品 60 秒内出现 3 条符合条件的评论 | 可能合并同批回复并发送一次固定提醒，不执行封号或拉黑 |
| 发送结果不明 | 保留本地待核实记录，停止对应作品，避免重复发送 |

### 使用步骤

1. 每次启动先点 **暂停 / 重选作品**。首次使用或登录过期时点「登录 / 验证」，自己完成 Edge 登录，再点「刷新作品列表」回到后台。
2. 选 1–4 个作品，先用「只看统计（不回复）」核对读取范围。这个模式不调用 AI，也不会发布。作品总数与页面实际加载的评论数可能不同。
3. 暂停后选择服务商，填写该服务商密钥、选择或手填模型 ID。可点「获取模型」更新候选项。测试模型会发出一次可能计费的固定问候。试读表情包只选一个作品，不公开发布。
4. 轮询默认在每轮完成后等待 20 秒，可设 5–3600 秒。可选补回最近 1 分钟至 7 天内已加载且符合条件的评论。账号记忆最多保存最近 7 天的 6 轮问答，可跨作品使用。
5. **「开启 AI 自动回复」会真实发布到抖音。** 先确认账号、作品、补回范围、服务商及图片与记忆开关。暂停不能撤回已提交的内容。

### 浏览器与过滤提示

- 独立版默认在后台运行。「浏览器转到前台 / 后台」在各作品完成当前轮次后，用相同的 Edge 专用配置重开浏览器。切换有短暂加载时间，当前页面临时操作不会保留。任务、选择、计数和去重保持不变。登录验证时先刷新作品列表再切换。
- 开启自动回复时，如果模型草稿命中敏感内容或联系方式过滤，程序会公开发送「命中敏感内容或联系方式过滤，换个话题试试。」代替原文。确认后计入自动回复，保留去重记录，不写入问答记忆。输入过滤、空输出、密钥泄露检查、人工标记和网络故障不会触发这句提示。

### 文字回复长度

发送到模型的新评论（包括图片配字）附加「回复最多200字，图片或文字形式回复。」。已加载的符合条件的文字不再因超过 300 字被跳过。图片仅用于理解评论，实际公开回复为单行文字。程序截取不超过 200 个 Unicode 码点、400 个 UTF-8 字节的前缀，短回复保持原长度。全中文通常最多 133 字，最后一句可能不完整。模型标记人工、拒答、空内容时跳过并记录原因。旧版记录为 manual 的评论不会自动重发。

### 使用边界

- 识别依赖网页结构和页面已加载的评论。隐藏或受限作品的过滤、跟帖归属和成功提示都可能因网页更新而失效。不能保证抓全历史评论。
- 多行草稿转为单行纯文本。连接异常时生成请求最多重试一次，可能额外计费。请在抖音核实未确认的发送记录。
- 自带九家服务商配置，支持自定义 HTTPS 中转及 Chat Completions、Responses、Anthropic Messages 三种协议。预设 ID 是示例，实际可用性、图片能力与费用由所选服务商决定。
- 只在有权管理的作品上使用，遵守平台规则。评论、启用的图片和记忆可能发送给模型服务商。请使用可信接口并保管好本机数据。

## English

A Windows desktop app for creators managing comments on their own Douyin posts. Select one to four posts and the app checks Douyin Creator Center in a background Edge session. The UI is in Chinese. The standalone app runs without Yingdao RPA. This is an independent project, unaffiliated with Douyin.

**Which follow-ups get a reply?** A viewer asks for a poem. You ask which season. If they reply “winter” to you, the app treats that follow-up as a new comment and can use their previous conversation. If they reply to another viewer in the same thread, the app skips it. It checks account IDs and skips ambiguous targets and your own comments.

### Operating guide

1. Click **暂停 / 重选作品** (Pause / reselect posts) every time you launch. Use **登录 / 验证** to sign in through Edge, then **刷新作品列表** to reload posts and switch back to background mode.
2. Select 1–4 posts. Start with **只看统计（不回复）** for read-only statistics without model requests or publishing. Check the loaded comments against the page total.
3. Pause to choose a provider, enter its key and select or type the model ID. **获取模型** refreshes candidates. A model test sends a fixed greeting and may incur charges. Sticker previews use one post and never publish.
4. The default wait is 20 seconds after each round, adjustable from 5 to 3,600 seconds. Optional backfill covers eligible loaded comments from the last minute to seven days. Optional memory retains up to six exchanges per viewer across posts for seven days.
5. **开启 AI 自动回复 publishes real replies.** Check the account, posts, backfill window, provider, images and memory first. Pausing cannot recall a submitted reply.

### Browser visibility and filtered output

The standalone app starts headless. Use **浏览器转到前台 / 后台** to show or hide Edge. Once active posts finish their current rounds, the app reopens the dedicated profile and keeps monitoring tasks, selections and counters. Temporary page state is lost. Finish login verification before switching.

In auto-reply mode, a draft caught by the sensitive content or contact filter is replaced with the public Chinese notice “命中敏感内容或联系方式过滤，换个话题试试。” It counts as a confirmed send but stays out of conversation memory. Blocked inputs, suspected keys, empty responses, manual review and network errors do not trigger this notice.

### Reply length

New text and image captions include a request to keep the answer within 200 characters. Images are input only. Public replies use the longest plain-text prefix within both 200 Unicode code points and 400 UTF-8 bytes. A sentence can be cut short. Empty, refused or manual-review results are skipped. Previous manual records are not automatically replayed.

### Behavior and limitations

- Three eligible comments from one viewer across posts within 60 seconds can trigger a fixed warning and suppress other replies in that batch. This does not block the account.
- The app relies on the current web UI. It cannot guarantee exhaustive coverage or perfect visibility filtering. Review uncertain sends on Douyin. An unconfirmed send retains its local pending record and stops that post to reduce duplicate replies.
- Drafts are flattened to plain, single-line text. A connection failure may trigger one additional billable generation request.
- Nine built-in provider profiles plus configurable HTTPS endpoints support Chat Completions, Responses and Anthropic Messages. Model availability, image support and pricing depend on your provider.
- Use only on posts you are authorized to manage and follow platform rules. The selected provider may receive comment text, enabled images and conversation history. Use a trusted endpoint.

<a id="comparison"></a>
## 相关项目对比 · Related projects

按各仓库公开文档比较使用场景，未进行统一性能测试。下表不推断其他项目缺少未提及的功能。<br>
This comparison covers documented workflows. It is not a benchmark and makes no assumptions about undocumented features.

| 项目 / Project | 公开文档中的重点 / Documented focus | 本项目侧重 / Focus here |
|---|---|---|
| [CipherNoct/douyin-cli](https://github.com/CipherNoct/douyin-cli) | 命令行增量读取嵌套回复、管理草稿 / CLI for incremental nested replies and draft management | 桌面选择作品，持续检查跟帖指向 / Desktop post selection and recurring reply-target checks |
| [Rain-at-Spring-Dawn/douyin-comment-bot](https://github.com/Rain-at-Spring-Dawn/douyin-comment-bot) | AI 生成与 DraftEditor 发布流程 / AI generation and browser-based DraftEditor posting | 限定到目标评论，单行整理后核对草稿 / Scope the editor to one comment and verify the normalized draft |
| [wenyg/douyin-creator-tools](https://github.com/wenyg/douyin-creator-tools) | 逐条交互决策、数据库与独立回复台账 / Interactive decisions and a separate reply ledger | Tk 窗口、SQLite 占位去重与页面回读 / Tk controls, SQLite reservations and page verification |
| [yongze233-ctrl/douyin-creator-toolkit](https://github.com/yongze233-ctrl/douyin-creator-toolkit) | 账号运营分析、情感分类与批量回复 / Account analytics, sentiment classification and bulk replies | 选定作品的持续互动与跨作品账号记忆 / Ongoing conversations and per-viewer memory across selected posts |

<a id="setup"></a>
## 安装与测试 · Setup and tests

Windows、Microsoft Edge、Python 3.11（含 Tk）。运行 JS 测试另需 Node.js。以下命令在项目根目录的 PowerShell 执行。<br>
Use Windows, Microsoft Edge and Python 3.11 with Tk. Node.js is required for the JavaScript tests only. Run these commands in PowerShell from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -B run_tests.py
.\.venv\Scripts\python.exe DouyinRelay.py
```

构建单文件程序，输出为 `dist/DouyinSwitch.exe`。<br>
Build the Windows executable at `dist/DouyinSwitch.exe`.

```powershell
.\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --name DouyinSwitch DouyinRelay.py
```

离线测试使用模拟数据，不验证付费 API、真实发布或网页兼容性。<br>
Offline tests use fixtures. They do not verify live billing, public posting or current page compatibility.

### 本机数据 · Local data

| 位置 / Location | 内容 / Contents |
|---|---|
| `%LOCALAPPDATA%\DouyinReply\Edge` | 浏览器登录状态 / Browser session data |
| `%LOCALAPPDATA%\douyin_reply_v2.db` | 发送去重、可读问答记录 / Send history and readable conversation text |

不要提交密钥、浏览器配置、数据库、日志或真实评论截图。「清空记忆」会清除所有对话记忆，保留去重记录。<br>
Never commit keys, browser profiles, databases, logs or screenshots of real comments. Clearing memory removes all stored conversations but retains send history.

[架构 / Architecture](ARCHITECTURE.md) · [模型 / Providers](PROVIDERS.md) · [中转站 / Relays](RELAY.md) · [测试 / Tests](TESTING.md) · [License](LICENSE)

详细技术文档以中文为主。The detailed technical notes are primarily in Chinese.
