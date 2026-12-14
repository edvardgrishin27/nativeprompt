[🇷🇺 Русский](README.md) · [🇬🇧 English](README.en.md) · 🇨🇳 中文

![nativeprompt：同一个提示词，每个模型给出不同的判断](docs/og.png)

# nativeprompt

**nativeprompt 按照你所用模型的官方规则检查提示词，指出需要修改的地方。每条建议都附有厂商文档链接。**

[![license](https://img.shields.io/badge/license-MIT-97ca00)](LICENSE)
[![python](https://img.shields.io/badge/python-3.9%2B-3776ab)](#安装)
[![dependencies](https://img.shields.io/badge/dependencies-zero-555555)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-2848-2ea043)](tests)
[![new models](https://img.shields.io/badge/GPT--6.3%20%C2%B7%20Gemini%204%20%C2%B7%20DeepSeek%20V4-supported-d97757)](#支持的模型)

Claude Code · Codex · Gemini CLI · Antigravity · DeepSeek Harness · Grok · Kimi · Qwen

> **非常适合新手。** AI 项目能否成功，很大程度上取决于你如何向模型布置任务。nativeprompt
> 告诉你如何为你的模型写提示词：该删什么、该补什么、用哪个命令启动。这样你能让模型发挥最大能力，
> 也不会妨碍它工作。久而久之，正确的写法会成为习惯，你需要的提示也会越来越少。

## 为什么需要它

不同模型对同一句话的理解不同。例如“一步一步思考”（think step by step）：

| 模型 | 厂商的说法 | nativeprompt 的处理 |
|---|---|---|
| Claude Fable 5.2 | 没有反对 | 保留 |
| Claude Opus 5.5 | 这句话只会推迟回答的开始 | 建议删除 |
| GPT-6.3 Astra | 模型会自己推理，强加的步骤反而有害 | 建议删除 |
| Gemini 4 Neon | 思考深度由思考级别决定，这句话可以保留 | 保留 |
| DeepSeek V4 Pro | 厂商没有公布提示词规则 | 保留 |

这样的差异有几十处，而且每个新模型都会改变一些规则。nativeprompt 掌握 7 个模型家族的规则，
并每周与厂商文档核对一次。

## 支持的模型

![nativeprompt 支持的模型](docs/models.zh.png)

**0.13.0 新增（2026 年 12 月 14 日）：**

- **GPT-6.3 Astra。** 来自 OpenAI 新模型指南的 6 条规则：重新检查关于格式、代码风格和设计的笼统指令，
  说明如何验证结果以及遇到阻塞时怎么办，约定工作中的进度更新，说明文本的读者，描述动画中的运动。
  此前工具会把该模型识别为 GPT-6 Astra，并给出另一份指南的建议。
- **Windows。** 钩子、Codex 技能和 `update` 使用 UTF-8 读写，不再因非 ASCII 文本而出错（PR #4）。
- **通过 pipx 安装时的技能。** 技能中的备用命令在这种情况下也能使用（#7）。

**0.12.0 新增（2026 年 12 月 5 日）：**

- **GPT-6.2 Astra 和 Sol。** 来自 OpenAI 指南的 6 条规则：模型默认回答更简短，可能会停下来等待确认；
  指南建议说明代码规范、字体和读者。
- **Gemini 4 Neon、Carbon、Hydrogen 和 Argon。** 按照 Google 表格给出思考级别，并新增一条关于
  “仔细想想”这类说法的规则。
- **DeepSeek V4 Pro 和 V4.1 Flash。** DeepSeek 没有公布提示词规则，所以工具只给出 DeepSeek Harness
  环境的建议，不会替厂商编造规则。
- **Antigravity 和 DeepSeek Harness。** 这两个环境可以运行多家厂商的模型。使用 `--cli antigravity`
  或 `--cli dsh` 后，启动命令、项目规则文件和推理强度的设置方式都来自该环境。
- **Claude Haiku 5.5。** 要求“展示思考过程”的提示现在可能被拒绝，工具会给出提醒。

## 工作原理

```mermaid
flowchart TD
    P["你的提示词"] --> D{"哪个模型，在哪个环境"}
    D --> R["模型厂商规则"]
    D --> S["环境规则：Antigravity、DeepSeek Harness"]
    R --> F["发现的问题，附文档链接"]
    S --> F
    F --> I["改进后的提示词，带占位符"]
    D --> H["启动命令和推理强度"]
```

1. **识别模型。** 读取 `--model`；如果没有，就查找 Claude Code 或 Codex 的会话信息、环境变量和配置文件。
2. **检查提示词。** 应用该模型的厂商规则，每条规则都链接到一页文档。
3. **显示结果。** 要改什么、为什么改、什么情况下这条建议不适用、用哪个命令启动、设置哪个推理强度。

工具几乎不改动你的文字：只把全大写改成正常大小写，去掉“能不能请你”之类的客套开头，
并用 `‹…›` 占位符补上缺失的部分。其余由你决定。

工具内部没有模型。分析在本地完成，不需要 API 密钥，也不会把提示词发送到网络。

## 安装

需要 Python 3.9 或更高版本，没有其他依赖。

```bash
pipx install nativeprompt
```

从 GitHub 安装最新版本：`pipx install git+https://github.com/edvardgrishin27/nativeprompt`。

## 快速开始

```bash
# 按模型检查提示词
nativeprompt improve "Refactor the payment module in src/pay.py" --model gpt-6.3-astra

# 在 Antigravity 环境中检查
nativeprompt improve "Refactor the payment module in src/pay.py" --model gemini-4-neon --cli antigravity

# 检查指令文件：CLAUDE.md、AGENTS.md、GEMINI.md、技能
nativeprompt audit . --model claude-opus-5-5

# 换用新模型时哪些规则会变化
nativeprompt migrate --from gpt-6.2-astra --to gpt-6.3-astra

# 显示全部规则及其来源
nativeprompt rules
```

报告用俄语输出，规则链接指向厂商的英文页面。

报告中的标记：`[+]` 表示“工具补充了文字”，`[!]` 表示“厂商建议删除，由你决定”。

## 在哪里运行

| 环境 | 如何添加技能 | 参数 | 项目规则文件 |
|---|---|---|---|
| Claude Code | `nativeprompt install` | 不需要 | `CLAUDE.md` |
| Codex | 使用 [`codex/integration`](codex/integration/) 中的片段 | 不需要 | `AGENTS.md` |
| Gemini CLI | 在终端运行 `nativeprompt` | 不需要 | `GEMINI.md` |
| **Antigravity** | `nativeprompt install --for antigravity` | `--cli antigravity` | `AGENTS.md` 或 `GEMINI.md` |
| **DeepSeek Harness** | `nativeprompt install --for dsh` | `--cli dsh` | `AGENTS.md` 或 `CLAUDE.md` |

添加技能后，直接对智能体说：“改进我的提示词：‹文本›”。

当模型不在它自己的 CLI 中运行时，使用 `--cli`。例如在 Antigravity 中使用 Claude Opus 5.5：
提示词规则来自 Anthropic，启动命令和推理强度来自 Antigravity。

## 命令

| 命令 | 作用 |
|---|---|
| `improve` | 检查提示词并输出改进版 |
| `audit` | 检查指令文件，输出 `文件:行: 规则` |
| `migrate` | 显示换用其他模型时哪些规则会变化 |
| `rules` | 输出某个模型家族或环境的规则及链接 |
| `detect` | 显示工具识别出的模型 |
| `install` | 为 Claude Code、Antigravity 或 DeepSeek Harness 添加技能 |
| `update` | 将规则与厂商当前文档进行比对 |

## 规则如何保持最新

```mermaid
flowchart TD
    V["厂商修改文档"] --> U["nativeprompt update，CI 每周运行"]
    U --> C["逐页文本差异"]
    C --> H["人工对照来源核对规则"]
    H --> W["update --write 记录快照"]
```

工具监控 69 个文档页面。页面一旦变化，CI 检查就会失败并显示具体改动。规则由人工更新，
不会自动合并，以免把错误带进规则表。

## 工具不做什么

- 不替你完成任务，缺失的内容用 `‹…›` 占位符标出。
- 不会擅自删除语句，有争议的地方只展示出来，由你决定。
- 不编造规则。厂商没有公布规则时，工具会直接说明。
- 不理解语义。检测基于文本模式，可能出错，所以每条建议都有一行“不适用”说明，告诉你何时可以忽略。

## 更多信息

- [完整参考（英文）](docs/reference.en.md)：每次提示的钩子、VS Code、Codex、推理强度。
- [工具承诺什么（英文）](CLAIMS.md)：可验证的说法及对应测试。
- [示例提示词](examples/prompts.md)。

## 许可证

[MIT](LICENSE)。作者：Edvard Grishin。
