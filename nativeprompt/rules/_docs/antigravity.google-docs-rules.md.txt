# Rules

Available on: Antigravity App, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE

Rules are persistent instructions, coding standards, and architectural constraints that Antigravity automatically discovers from your filesystem and injects into the agent’s context across sessions. Write a rule for constraints and invariants that always hold in your codebase; to compare rules with [skills](/docs/skills) (multi-step workflows) and [hooks](/docs/hooks) (automated shell checks), see [Extending Antigravity](/docs/learn/extending-antigravity/).

Remote Agents

`AGENTS.md` and `GEMINI.md` files in attached GitHub repositories and in your persistent remote `~/.gemini` directory load automatically in remote conversations. [Learn more](/docs/remote-agents#rules-and-skills).

## Add your first rule

Start with `AGENTS.md` for project-wide conventions that apply to every turn, or create a file in `.agents/rules/` when you want a rule to activate only for matching files or tasks.

### Always-active workspace rule (`AGENTS.md`)

Create `AGENTS.md` in your workspace root—no frontmatter required:

```markdown
# Workspace rules

- Always use `zod` to validate external inputs and API payloads.
- Never import `internal/` modules across top-level packages.
- Run unit tests before finalizing code edits.
```

### Scoped rule (`.agents/rules/*.md`)

To load a rule only when the agent works with specific files, create a Markdown file inside `.agents/rules/` with YAML frontmatter declaring a `trigger`:

```markdown
---
trigger: glob
globs: "*.ts, *.tsx"
description: "TypeScript coding conventions and type-safety requirements."
---

# TypeScript rules

- Avoid `any`; use `unknown` and narrow types with type guards.
- Export explicit return types on public module functions.
```

Antigravity automatically discovers both files and injects matching rules into the agent’s context.

## Where rules are stored

Antigravity discovers rules across your workspace and your global configuration. Rules are **cumulative**, not replacement-based: Antigravity combines every rule it finds into the agent’s context.

### Directory-scoped rules

Place `AGENTS.md`, `GEMINI.md`, or a `.agents/rules/` directory in your workspace folder and in any parent folder up to the repository root. Antigravity loads rules from each level:

*   `<dir>/AGENTS.md` or `<dir>/GEMINI.md` _(always active, no frontmatter required)_
*   `<dir>/.agents/AGENTS.md` or `<dir>/.agents/GEMINI.md` _(always active, no frontmatter required)_
*   `<dir>/.agents/rules/*.md` _(YAML frontmatter required; legacy `<dir>/.agent/rules/*.md` is also supported)_

Antigravity doesn’t load rules from subfolders below the workspace folder, even when the agent reads or edits files there. For full traversal rules, see [Customization discovery](/docs/customization-discovery#workspace-folders-and-parent-directories).

### Global rules

Global rules apply across all projects on your workstation:

*   **Standalone global files** (no frontmatter needed, always active): `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, or `~/.gemini/config/GEMINI.md`
*   **Modular global rules** (YAML frontmatter required): `~/.gemini/config/rules/*.md`

Flat directory scanning

Antigravity scans only immediate `.md` children inside `.agents/rules/` (such as `.agents/rules/typescript.md`). Antigravity ignores files nested in subdirectories (such as `.agents/rules/frontend/react.md`) unless you explicitly register them in `.agents/rules.json`.

## Manage rules by surface

Select your surface to see how to inspect or create rules and any surface-specific paths:

### Antigravity App

Create or edit rule files directly on disk, or inspect loaded rules in the Antigravity App:

1.  Click **Plugins** in the left sidebar and open the **Installed** tab.
2.  Expand **Skills & Rules**, then filter the list to **Rules**.
3.  To view project-scoped rules, open **Settings**, select the project under **Projects**, and scroll to **Customizations**.

Antigravity App loads all directory-scoped and global locations listed above.

### Antigravity CLI

Antigravity CLI evaluates directory-scoped, global, and plugin rules during prompt expansion:

*   **Workspace and directory rules**: Resolved from the folder where you start `agy` up to the repository root.
*   **Global rules**: Loads all standalone and modular global locations listed above.
*   **Plugin rules**: Automatically activates rules packaged inside installed [plugins](/docs/plugins) under `~/.gemini/config/plugins/<plugin-folder>/rules/`.

Note

Antigravity CLI doesn’t support `@`\-mentioning `manual` rules.

### Antigravity IDE & Extensions

Create or manage rules from the agent side panel:

1.  Click the **…** menu at the top of the agent side panel.
2.  Select **Customizations**, then open the **Rules** tab.
3.  Click **\+ Global** for workstation-wide rules or **\+ Workspace** for project-specific rules.

Antigravity IDE and extensions load directory-scoped workspace rules plus global rules from `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, and `~/.gemini/config/rules/*.md`.

## YAML frontmatter and activation modes

Frontmatter requirements depend on the file type:

*   **`AGENTS.md` and `GEMINI.md` don’t require frontmatter.** Antigravity keeps these standalone files continuously active (`always_on`). You can optionally add leading YAML frontmatter with a `description` (or `summary` as a fallback) so Antigravity displays a concise summary and uses it as fallback context if the rule is demoted under the 20,000-token rules budget. Missing or malformed frontmatter fails open without modifying the rule content.
*   **Every `.md` file inside `rules/` must start with YAML frontmatter** that declares a valid `trigger`.

Missing frontmatter or invalid trigger

If a file in `.agents/rules/*.md` omits frontmatter or uses an unrecognized `trigger` value (such as camelCase `alwaysOn` or `modelDecision`), Antigravity silently discards the rule.

### Supported frontmatter keys

Rules in `.agents/rules/` support these YAML frontmatter fields:

```yaml
---
trigger: model_decision       # Required: always_on | model_decision | glob | manual
description: "..."            # Required for model_decision; recommended for all rules
globs: "*.ts, *.tsx"          # Required for glob (singular `glob:` is also accepted)
---
```

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `trigger` | `string` | **Yes** | Controls how and when the rule activates: `model_decision`, `always_on`, `glob`, or `manual`. |
| `description` | `string` | **Required** for `model_decision` | Concise summary of when the rule applies. Antigravity injects this summary into the prompt index for `model_decision` rules and uses it as fallback context if an `always_on` rule exceeds the token budget. |
| `globs` _(or `glob`)_ | `string` | **Required** for `glob` | Comma-separated file glob patterns (for example, `"*.py, *_test.py"`). Wrap patterns starting with `*` in quotes so YAML doesn’t treat `*` as an alias anchor. |

### Activation modes

Set `trigger` to control when Antigravity loads a rule into context:

| Mode | When it loads | Best for |
| --- | --- | --- |
| `model_decision` | Injects only path and `description` upfront (progressive disclosure); agent reads the full rule when your task matches. | Detailed domain guides that shouldn’t consume tokens on unrelated tasks. |
| `always_on` | Injects full content into the system prompt on every turn. | Universal constraints (prefer `AGENTS.md` when you don’t need frontmatter). |
| `glob` | Activates automatically when the agent interacts with files matching any pattern in `globs`. | Language-, framework-, or directory-specific conventions. |
| `manual` | Never loads automatically; added only when you [`@`\-mention it](/docs/at-mentions). Not supported in Antigravity CLI. | Release checklists, audit rubrics, and on-demand review standards. |

**Example: `model_decision` rule**

```markdown
---
trigger: model_decision
description: "Apply these guidelines whenever writing or reviewing database migrations or SQL schema changes."
---

# Database migration rules

1. Never drop or rename a column in a single deployment; use an expand-and-contract migration.
2. Always add `CONCURRENTLY` when creating indexes on existing tables in PostgreSQL.
```

**Example: `glob` rule**

```markdown
---
trigger: glob
globs: "*.proto, **/*.pb.go"
description: "Protobuf schema design and backward-compatibility rules."
---

# Protobuf conventions

- Never reuse a deleted field number; always mark both the field number and name as `reserved`.
```

## Advanced configuration and limits

### File includes

Inside any rule file (`AGENTS.md`, `GEMINI.md`, or `.agents/rules/*.md`), you can reference external files with two `@` syntaxes:

*   **`@[label](path)`** (inline contents): Splices the target file’s contents directly into the rule before prompt evaluation and size-limit checks. Relative paths resolve from the directory containing the rule file, and `~/` expands to your home directory. If the included file contains YAML frontmatter, Antigravity strips it and includes only the Markdown body.
*   **`@filename`** (canonical path reference): Doesn’t inline file contents. Resolves the path (relative to the rule file, workspace-relative, or absolute) and rewrites it to a canonical absolute workspace path (`@/workspace/path`) so the agent gets an unambiguous file pointer.

```markdown
Follow our shared API design standards:
@[API Design Standards](../docs/api-standards.md)

When updating database models, check @src/db/schema.ts first.
```

### Share rules across projects

To share rules stored outside `.agents/rules/` or include nested subdirectories while preserving YAML frontmatter and triggers, create `.agents/rules.json`:

```json
{
  "inherits": [
    { "path": "../shared-config/.agents/rules.json" }
  ],
  "entries": [
    {
      "path": "../shared-rules",
      "exclude": ["deprecated_rules.md", "draft_rules.md"]
    },
    {
      "path": ".agents/rules",
      "include_only": ["frontend/react.md"]
    }
  ]
}
```

Directory entries in `rules.json` use the same one-level scan depth as `.agents/rules/`, so list nested files in `include_only`. Paths starting with `~` or `~/` (`~\` on Windows) expand to your home directory.

To load shared rules across all projects, create `~/.gemini/config/rules.json`. To load per-user rules from a shared repository, configure `personal_customization_dir` in `.gemini/config.json` at the repository root with a `{user}` placeholder. See [Customization discovery](/docs/customization-discovery#discovery-manifests) and [Personal folders in a shared repository](/docs/customization-discovery#personal-folders-in-a-shared-repository).

### Size limits and token budgets

To prevent rules from exhausting the context window, Antigravity enforces two limits:

| Limit | Threshold | Behavior when exceeded |
| --- | --- | --- |
| **Per-file limit** | 24 KB (`24,000` bytes) | Antigravity truncates any single rule file over 24,000 bytes (measured after expanding `@[label](path)` includes). |
| **Aggregate rules budget** | 20,000 tokens | All active global and `always_on` rules share a 20,000-token budget separate from the customization budget (plugins such as skills and MCP). When exceeded, Antigravity demotes the largest rule files from inline text to lightweight pointers (`- <path>: <description>`) so the agent can read them on demand. |

## Next steps

*   [Extending Antigravity](/docs/learn/extending-antigravity/): Choose between rules, skills, hooks, MCP servers, and plugins.
*   [Prompting and instructions](/docs/learn/prompting): Learn how workspace rules, reusable skills, and turn prompts layer together.
*   [Agent skills](/docs/skills): Package multi-step procedures that load on demand.
*   [Customization discovery](/docs/customization-discovery): Review one-level scan depth, discovery manifests (`rules.json`), and per-user repository folders.
*   [Customizations command (`/agy-customizations`)](/docs/commands/agy-customizations): Load the built-in customization guide in chat to create or troubleshoot rules.
*   [Learn command (`/learn`)](/docs/commands/learn): Turn session corrections into persistent rules and skills.