以下仅适用于内置厂商。自定义地址、协议和密钥见 [中转站](RELAY.md)。

# 接口与模型预设

以下是迁移时从代码提取的内置选项。首项为默认值。它们可能随厂商调整而失效，未逐一使用付费账号验证。

| 服务商 | API 根地址 | 可选环境变量 | 模型 ID |
|---|---|---|---|
| DeepSeek | https://api.deepseek.com | `DEEPSEEK_API_KEY` | deepseek-flash、deepseek-v4-pro |
| Anthropic | https://api.anthropic.com/v1 | `ANTHROPIC_API_KEY` | claude-sonnet-5-6、claude-haiku-5-5、claude-opus-5-6 |
| Kimi | https://api.moonshot.cn/v1 | `MOONSHOT_API_KEY` | kimi-k3.1-pro、kimi-k3.1-pro-highspeed |
| Gemini | https://generativelanguage.googleapis.com/v1beta/openai | `GEMINI_API_KEY` | gemini-helium、gemini-4-neon、gemini-4-carbon、gemini-3.8-flash |
| GLM 智谱 | https://open.bigmodel.cn/api/paas/v4 | `ZHIPU_API_KEY` | glm-5.3-flash、glm-5.4、glm-5.3、glm-4.7-flash |
| OpenAI GPT | https://api.openai.com/v1 | `OPENAI_API_KEY` | gpt-6.1-terra、gpt-6.2-sol、gpt-6.3-astra、gpt-6-luna、gpt-5.4-mini |
| Grok (xAI) | https://api.x.ai/v1 | `XAI_API_KEY` | grok-4.7、grok-4.20-reasoning |
| Groq | https://api.groq.com/openai/v1 | `GROQ_API_KEY` | openai/gpt-oss-20b、openai/gpt-oss-120b |
| 通义千问 | https://dashscope.aliyuncs.com/compatible-mode/v1 | `DASHSCOPE_API_KEY` | qwen3.8-flash、qwen3.7-plus、qwen4-max、qwen-plus |

## 调用契约

启动时把当前服务商、模型 ID 和该服务商密钥固定为 config。生成请求使用下拉框或手填的 ID 原值。api 只拼接内置根地址和下面的路径，禁止自动跟随重定向。模型列表超时参数为 15 秒，生成请求为 55 秒。网络请求在后台线程运行，结果通过 Queue 交给 Tk 主线程。

| 服务商 | 相对路径和鉴权 | 请求与成功响应 |
|---|---|---|
| Anthropic | POST /messages，x-api-key 和 anthropic-version 2023-06-01 | system 独立传入，messages 含历史和本轮消息，图片为 base64 source。只接受 stop_reason 为 end_turn，拼接 content 中的 text 块。 |
| OpenAI GPT | POST /responses，Bearer | instructions、input、store=false，图文为 input_text 与 input_image。只接受 completed，提取 output 的 message 中的 output_text。 |
| 其余七家 | POST /chat/completions，Bearer | messages 首条为 system，图片为 image_url 数据 URI。取 choices[0].message.content，要求 finish_reason 为 stop。DeepSeek 额外关闭思考并限制 max_tokens 为 256。 |

「获取模型」调用当前根地址下的 GET /models，使用同厂商鉴权。读取 data 数组中的 id，去除 models/ 前缀，过滤部分非对话模型、去重并优先排列预设。只处理首个响应，不自动分页，也不探测图像能力。返回为空或失败时保留先前列表；切换厂商重新装入预设，保留各自选中的 ID 和密钥。过期请求的返回值在厂商或密钥已切换时丢弃。

## 新增服务商的最小步骤

1. 在 PROVIDERS 加入固定根地址、默认模型和环境变量名称。在 MODELS 加同名键，首项与默认模型一致。不要在源码中放实际密钥。
2. 比较其鉴权、模型发现、图片、历史、生成与结束协议，按需修改 api、fetch_models 和 generate。无法确认成功时不返回待发文本。
3. 在 tests/models.py 增加该协议的模拟响应和请求断言，检查 tests/picker.py 的密钥隔离用例。更新本表并运行 python -B run_tests.py。
