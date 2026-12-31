# 更新日志 / Changelog

## v1.0.0 · 浏览器切换与回复处理 / Browser visibility and reply handling

**Windows 用户**：下载附件 `DouyinSwitch.exe`，退出旧版后启动。需要 Microsoft Edge。每次启动先点 **暂停 / 重选作品**，再选择作品。建议先用「只看统计（不回复）」核对范围。

### 本次更新

- **浏览器前后台切换**：点击「浏览器转到前台」或「浏览器转到后台」。助手会等各作品完成当前轮次，再用原登录配置重开 Edge。任务、作品选择和计数保留，网页临时状态会丢失。
- **过滤后的公开提示**：开启自动回复后，如果模型输出命中敏感内容或联系方式过滤，助手会改发「命中敏感内容或联系方式过滤，换个话题试试。」确认后计入自动回复并去重，不写入对话记忆。输入被拦截、空回答、拒答、人工标记、疑似密钥或网络故障不会触发这句提示。
- **长回复处理**：取消原有 80 字和 100 字的丢弃条件。文字及图片配字请求会附加长度要求。回复整理成单行纯文本，保留最多 200 个字符且不超过 400 个 UTF-8 字节的前缀。纯中文通常最多 133 字，可能截断末句。图片仅用于识别，发布内容仍为文字。
- **诊断与测试**：日志显示草稿字符数、字节数和跳过原因。新增三种模型协议、长度边界、过滤提示去重、记忆隔离和多作品切换测试。

### English

Download `DouyinSwitch.exe` on Windows with Microsoft Edge installed. Close the old app before launching. Click **暂停 / 重选作品** (Pause / reselect posts) on every launch. Check the scope in read-only mode before enabling public replies.

- **Show or hide Edge** between monitoring rounds. Edge reopens with the same login profile. Tasks, selected posts and counters persist. Temporary page state is lost.
- **Public fallback notice** in auto-reply mode. If the generated text triggers the sensitive content or contact filter, the app posts a fixed Chinese notice asking the viewer to change topics. The notice counts as a confirmed reply and is deduplicated but excluded from conversation memory. Blocked inputs, empty results, refusals, manual review, suspected credentials and network errors do not trigger it.
- **Long replies** are no longer discarded at 80 or 100 characters. The app requests concise replies and keeps a single-line prefix of up to 200 Unicode code points and 400 UTF-8 bytes. The last sentence may be incomplete. Image comments are supported as input. Published replies are text only.
- **Diagnostics and tests** now cover draft lengths, skip reasons, three model protocols, filtered replies, memory isolation and multi-post switching.

### 验证 / Verification

离线回归测试和独立 Edge 切换测试已通过。本次未在抖音公开发评论。  
Offline regression and isolated Edge switching tests passed. No live comments were posted for release validation.

SHA-256 · `DouyinSwitch.exe`

```text
4638829885d4a706943675ce61e6a6c9c7dfd53696c755e6ee4c9b85926f3c37
```
