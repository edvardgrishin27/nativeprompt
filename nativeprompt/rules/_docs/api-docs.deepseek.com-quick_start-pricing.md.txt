# Models & Pricing

Model prices are listed per 1M tokens. A token, the smallest unit of text that the model recognizes, can be a word, a number, or even a punctuation mark. We bill model usage based on the total number of input and output tokens by the model.

***

## Model Details

| MODEL                       | MODEL                                                                                          | MODEL                                                                                          | deepseek-flash(1)                                                                                                                                      | deepseek-v4-pro                                                                                                                                        |
| --------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| BASE URL (OpenAI Format)    | BASE URL (OpenAI Format)                                                                       | BASE URL (OpenAI Format)                                                                       | <https://api.deepseek.com>                                                                                                                             | <https://api.deepseek.com>                                                                                                                             |
| BASE URL (Anthropic Format) | BASE URL (Anthropic Format)                                                                    | BASE URL (Anthropic Format)                                                                    | <https://api.deepseek.com/anthropic>                                                                                                                   | <https://api.deepseek.com/anthropic>                                                                                                                   |
| MODEL VERSION               | MODEL VERSION                                                                                  | MODEL VERSION                                                                                  | DeepSeek-V4.1-Flash-1214                                                                                                                               | DeepSeek-V4-Pro-0813                                                                                                                                   |
| THINKING MODE               | THINKING MODE                                                                                  | THINKING MODE                                                                                  | Supports both non-thinking and thinking (default) modes / See [Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode.md) for how to switch | Supports both non-thinking and thinking (default) modes / See [Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode.md) for how to switch |
| CONTEXT LENGTH              | CONTEXT LENGTH                                                                                 | CONTEXT LENGTH                                                                                 | 1M                                                                                                                                                     | 1M                                                                                                                                                     |
| MAX OUTPUT                  | MAX OUTPUT                                                                                     | MAX OUTPUT                                                                                     | MAXIMUM: 384K                                                                                                                                          | MAXIMUM: 384K                                                                                                                                          |
| FEATURES                    | [Json Output](https://api-docs.deepseek.com/guides/json_mode.md)                               | [Json Output](https://api-docs.deepseek.com/guides/json_mode.md)                               | ✓                                                                                                                                                      | ✓                                                                                                                                                      |
| FEATURES                    | [Tool Calls](https://api-docs.deepseek.com/guides/tool_calls.md)                               | [Tool Calls](https://api-docs.deepseek.com/guides/tool_calls.md)                               | ✓                                                                                                                                                      | ✓                                                                                                                                                      |
| FEATURES                    | [Responses API](https://api-docs.deepseek.com/guides/responses_api.md)                         | [Responses API](https://api-docs.deepseek.com/guides/responses_api.md)                         | ✓                                                                                                                                                      | ✓                                                                                                                                                      |
| FEATURES                    | [Anthropic API](https://api-docs.deepseek.com/guides/anthropic_api.md)                         | [Anthropic API](https://api-docs.deepseek.com/guides/anthropic_api.md)                         | ✓                                                                                                                                                      | ✓                                                                                                                                                      |
| FEATURES                    | [Chat Prefix Completion（Beta）](https://api-docs.deepseek.com/guides/chat_prefix_completion.md) | [Chat Prefix Completion（Beta）](https://api-docs.deepseek.com/guides/chat_prefix_completion.md) | ✓                                                                                                                                                      | ✓                                                                                                                                                      |
| FEATURES                    | [FIM Completion（Beta）](https://api-docs.deepseek.com/guides/fim_completion.md)                 | [FIM Completion（Beta）](https://api-docs.deepseek.com/guides/fim_completion.md)                 | Non-thinking mode only                                                                                                                                 | Non-thinking mode only                                                                                                                                 |
| FEATURES                    | [Vision](https://api-docs.deepseek.com/guides/vision.md)                                       | [Vision](https://api-docs.deepseek.com/guides/vision.md)                                       | ✓                                                                                                                                                      | Not supported                                                                                                                                          |
| PRICING(2)                  | 1M INPUT TOKENS / (CACHE HIT)                                                                  | OFF-PEAK                                                                                       | $0.003                                                                                                                                                 | $0.022                                                                                                                                                 |
| PRICING(2)                  | 1M INPUT TOKENS / (CACHE HIT)                                                                  | PEAK                                                                                           | $0.006                                                                                                                                                 | $0.044                                                                                                                                                 |
| PRICING(2)                  | 1M INPUT TOKENS / (CACHE MISS)                                                                 | OFF-PEAK                                                                                       | $0.15                                                                                                                                                  | $0.66                                                                                                                                                  |
| PRICING(2)                  | 1M INPUT TOKENS / (CACHE MISS)                                                                 | PEAK                                                                                           | $0.3                                                                                                                                                   | $1.32                                                                                                                                                  |
| PRICING(2)                  | 1M OUTPUT TOKENS                                                                               | OFF-PEAK                                                                                       | $0.6                                                                                                                                                   | $1.98                                                                                                                                                  |
| PRICING(2)                  | 1M OUTPUT TOKENS                                                                               | PEAK                                                                                           | $1.2                                                                                                                                                   | $3.96                                                                                                                                                  |
| Concurrency Limit(3)        | Concurrency Limit(3)                                                                           | Concurrency Limit(3)                                                                           | 2500                                                                                                                                                   | 500                                                                                                                                                    |

(1) Use `deepseek-flash` as the model name. It is now served by DeepSeek-V4.1-Flash-1214, and the calling method remains unchanged. The legacy names `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` are still accepted, but the corresponding models have been retired, their requests are served by the DeepSeek-V4.1-Flash-1214 model and billed at the Flash price.

(2) Off-peak rates are half of the peak rates. Peak hours are 01:00 - 04:00 and 06:00 - 10:00 UTC, Monday through Friday, excluding Chinese public holidays. All other hours are off-peak, including weekends and Chinese public holidays in full.

(3) For more details on concurrency limits, please refer to [Rate Limit & Isolation](https://api-docs.deepseek.com/quick_start/rate_limit.md).

***

<a id="search--fetch-pricing"></a>

<a id="web-tools-pricing"></a>

## Search & Fetch API Pricing

The [Search and Fetch APIs](https://api-docs.deepseek.com/guides/search.md) are billed per use.

| Item              | Unit                          | Price |
| ----------------- | ----------------------------- | ----- |
| Search API (text) | Per 1,000 successful requests | $0.75 |
| Fetch API         | Per 1,000 successful requests | $0.75 |

For the billing rules, see [Search & Fetch](https://api-docs.deepseek.com/guides/search.md).

Starting 12:00 on November 18, 2026 (Beijing Time, UTC+8), the server-side search and web fetch tool calls triggered when calling the model are no longer billed; the results they return are appended to the model context and billed as model token usage. Server-side search is triggered when you use the [web tools](https://api-docs.deepseek.com/guides/web_tools.md), the [`web_search` tool in the Anthropic API](https://api-docs.deepseek.com/guides/anthropic_api.md#server-tool-usage) or the [`web_search` tool in the Responses API](https://api-docs.deepseek.com/guides/responses_api.md#tools).

***

<a id="ocr-pricing"></a>

## File Parsing & OCR Pricing

| Item                                                                                                                             | Unit            | Price  |
| -------------------------------------------------------------------------------------------------------------------------------- | --------------- | ------ |
| [File parsing](https://api-docs.deepseek.com/guides/document_parsing.md), [OCR API](https://api-docs.deepseek.com/guides/ocr.md) | Per 1,000 pages | $0.225 |

<a id="speech-pricing"></a>

## Speech Pricing

| API                                                                 | Unit                  | List price | Limited-time price (50% off) |
| ------------------------------------------------------------------- | --------------------- | ---------- | ---------------------------- |
| [Text to Speech (TTS)](https://api-docs.deepseek.com/guides/tts.md) | Per 10,000 characters | $0.45      | $0.225                       |
| [Speech to Text (ASR)](https://api-docs.deepseek.com/guides/asr.md) | Per hour of audio     | $0.116     | $0.058                       |

***

## Deduction Rules

For model usage, the expense = number of tokens × price. Search API and Fetch API calls are charged per use at the rates above.
The corresponding fees will be directly deducted from your topped-up balance or granted balance, with a preference for using the granted balance first when both balances are available.

Product prices may vary and DeepSeek reserves the right to adjust them. We recommend topping up based on your actual usage and regularly checking this page for the most recent pricing information.
