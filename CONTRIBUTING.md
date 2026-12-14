# Contributing

Issues and pull requests are welcome, in English or Russian.

## Rules for rules

- Every rule cites an official vendor document. A new rule needs a new source link.
- The tool does not invent rules for a vendor that publishes none (see DeepSeek).
- The core stays zero-dependency: Python standard library only.

## Before you open a pull request

```bash
pip install pytest
python -m pytest -q
```

- Code for a specific agent host goes in its own folder (see `codex/`), not in the core.
- Keep the change small and say in the description what it fixes and how you checked it.

## Vendor documentation updates

A weekly workflow checks the vendor documentation pages and opens a pull request when one of them
changes. The maintainer then checks the affected rules in `nativeprompt/rules/*.json`.

I review pull requests and triage issues within a week.
