[🇷🇺 Русский](README.md) · 🇬🇧 English · [🇨🇳 中文](README.zh-CN.md)

![nativeprompt: one prompt, a different verdict from each model](docs/og.png)

# nativeprompt

**nativeprompt checks your prompt against the official rules of the model that you use. It shows
what to change. Each recommendation has a link to the vendor documentation.**

[![license](https://img.shields.io/badge/license-MIT-97ca00)](LICENSE)
[![python](https://img.shields.io/badge/python-3.9%2B-3776ab)](#install)
[![dependencies](https://img.shields.io/badge/dependencies-zero-555555)](pyproject.toml)
[![tests](https://img.shields.io/badge/tests-2848-2ea043)](tests)
[![new models](https://img.shields.io/badge/GPT--6.3%20%C2%B7%20Gemini%204%20%C2%B7%20DeepSeek%20V4-supported-d97757)](#supported-models)

Claude Code · Codex · Gemini CLI · Antigravity · DeepSeek Harness · Grok · Kimi · Qwen

> **A good tool for beginners.** The result of an AI project depends much on how you give the
> task to the model. nativeprompt tells you how to write prompts for your model: what to remove,
> what to add and which command to use. Thus you get the best result from the model, and you do
> not prevent its work. In time, correct prompts become a habit, and you need fewer hints.

## Why you need it

Different models read the same text in different ways. Example: "think step by step".

| Model | What the vendor says | What nativeprompt does |
|---|---|---|
| Claude Fable 5.2 | no objection | keeps the phrase |
| Claude Opus 5.5 | the phrase only delays the start of the answer | recommends to remove it |
| GPT-6.3 Astra | the model reasons on its own, fixed steps decrease quality | recommends to remove it |
| Gemini 4 Neon | the thinking level sets the depth, the phrase is permitted | keeps the phrase |
| DeepSeek V4 Pro | the vendor does not publish prompting rules | keeps the phrase |

There are many differences of this type. Each new model changes some rules. nativeprompt knows
the rules of 7 model families. It compares them with the vendor documentation each week.

## Supported models

![Models that nativeprompt supports](docs/models.en.png)

**New in 0.13.0 (14 December 2026):**

- **GPT-6.3 Astra.** 6 rules from the OpenAI guide for the new model. Check again broad
  instructions about formatting, code style and design. Tell the model how to verify the result
  and what to do when a step is blocked. Agree on progress updates. Name the reader of a text.
  Describe the motion in an animation. Before, the tool identified this model as GPT-6 Astra and
  gave advice from a different guide.
- **Windows.** The hook, the Codex skill and `update` read and write UTF-8. They do not fail on
  non-ASCII text (PR #4).
- **Skill with pipx.** The fallback command in the skill works when you install with pipx (#7).

**New in 0.12.0 (5 December 2026):**

- **GPT-6.2 Astra and Sol.** 6 rules from the OpenAI guide. The model writes short answers by
  default. It can stop and wait for a confirmation. The guide tells you to give code rules,
  the typeface and the reader.
- **Gemini 4 Neon, Carbon, Hydrogen and Argon.** Thinking levels from the Google tables. One rule
  about phrases such as "think carefully".
- **DeepSeek V4 Pro and V4.1 Flash.** DeepSeek does not publish prompting rules. Thus the tool gives
  only the advice of the DeepSeek Harness environment. The tool does not invent rules.
- **Antigravity and DeepSeek Harness.** These two environments run models from many vendors.
  Use `--cli antigravity` or `--cli dsh`. Then the tool takes the launch commands, the project
  rules file and the effort setting from the environment.
- **Claude Haiku 5.5.** A request to "show your reasoning" can now cause a refusal. The tool
  gives a warning about it.

## How it works

```mermaid
flowchart TD
    P["Your prompt"] --> D{"Which model, which environment"}
    D --> R["Model vendor rules"]
    D --> S["Environment rules: Antigravity, DeepSeek Harness"]
    R --> F["Findings with links to the docs"]
    S --> F
    F --> I["Improved prompt with placeholders"]
    D --> H["Launch command and effort level"]
```

1. **The tool finds the model.** It reads `--model`. If you do not give it, the tool reads the
   Claude Code or Codex session data, the environment variables and the settings files.
2. **The tool checks the prompt.** It applies the vendor rules for this model. Each rule has a
   link to a documentation page.
3. **The tool shows the result.** You see what to change and why. You also see when the
   recommendation does not apply, which launch command to use and which effort level to set.

The tool makes only small changes to your text. It changes CAPITAL LETTERS to normal case. It
removes polite openers such as "could you please". It adds missing sections as `‹…›`
placeholders. You make all other decisions.

The tool does not contain a model. It works locally. It does not need an API key, and it does
not send your prompt to the network.

## Install

You need Python 3.9 or newer. There are no other dependencies.

```bash
pipx install nativeprompt
```

To get the latest version from GitHub: `pipx install git+https://github.com/edvardgrishin27/nativeprompt`.

## Quick start

```bash
# check a prompt for a model
nativeprompt improve "Refactor the payment module in src/pay.py" --model gpt-6.3-astra

# the same check in the Antigravity environment
nativeprompt improve "Refactor the payment module in src/pay.py" --model gemini-4-neon --cli antigravity

# check instruction files: CLAUDE.md, AGENTS.md, GEMINI.md, skills
nativeprompt audit . --model claude-opus-5-5

# see the rule changes when you move to a new model
nativeprompt migrate --from gpt-6.2-astra --to gpt-6.3-astra

# show all rules and their sources
nativeprompt rules
```

The tool prints its report in Russian. The rule links go to the English vendor pages.

Marks in the report: `[+]` means "the tool added text". `[!]` means "the vendor recommends to
remove this, you decide".

## Where to run it

| Environment | How to add the skill | Flag | Project rules file |
|---|---|---|---|
| Claude Code | `nativeprompt install` | not necessary | `CLAUDE.md` |
| Codex | snippet from [`codex/integration`](codex/integration/) | not necessary | `AGENTS.md` |
| Gemini CLI | run `nativeprompt` in the terminal | not necessary | `GEMINI.md` |
| **Antigravity** | `nativeprompt install --for antigravity` | `--cli antigravity` | `AGENTS.md` or `GEMINI.md` |
| **DeepSeek Harness** | `nativeprompt install --for dsh` | `--cli dsh` | `AGENTS.md` or `CLAUDE.md` |

After you add the skill, ask the agent: "improve my prompt: ‹text›".

Use `--cli` when the model does not run in its own CLI. Example: Claude Opus 5.5 in Antigravity.
The prompting rules come from Anthropic. The launch commands and the effort level come from
Antigravity.

## Commands

| Command | What it does |
|---|---|
| `improve` | checks a prompt and prints an improved version |
| `audit` | checks instruction files and prints `file:line: rule` |
| `migrate` | shows the rules that change when you move to a different model |
| `rules` | prints the rules of a model family or an environment, with links |
| `detect` | shows the model that the tool found |
| `install` | adds the skill to Claude Code, Antigravity or DeepSeek Harness |
| `update` | compares the rules with the current vendor documentation |

## How the rules stay current

```mermaid
flowchart TD
    V["The vendor changes the documentation"] --> U["nativeprompt update each week in CI"]
    U --> C["Text difference for each page"]
    C --> H["A person compares the rules with the source"]
    H --> W["update --write records the snapshot"]
```

The tool monitors 69 documentation pages. When a page changes, the CI check fails. It shows the
changed text. A person then updates the rules. The tool does not merge rule changes
automatically, because an automatic change can add an error.

## Limits

- The tool does not complete your task for you. It marks missing data with a `‹…›` placeholder.
- The tool does not remove phrases without your decision. It shows them, and you decide.
- The tool does not invent rules. If a vendor publishes no rules, the tool tells you.
- The tool does not understand meaning. Its detectors use text patterns, and they can be
  incorrect. Thus each recommendation has a "does not apply" line. This line tells you when to
  ignore the recommendation.

## More information

- [Full reference](docs/reference.en.md): the hook for each prompt, VS Code, Codex, effort levels.
- [What the tool promises](CLAIMS.md): claims that you can verify, and the tests for them.
- [Example prompts](examples/prompts.md).

## License

[MIT](LICENSE). Author: Edvard Grishin.
