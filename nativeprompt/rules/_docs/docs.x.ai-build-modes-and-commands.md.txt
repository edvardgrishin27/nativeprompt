# Modes and commands

The TUI has pager-local slash commands, plus a smaller set provided by `xai-grok-shell`. User-invocable skills also appear as slash commands.

In the TUI, `Shift+Tab` cycles session modes: Agent → Plan → Ask → Auto (when available) → Always-approve. For the full key reference, see [Keyboard Shortcuts](/build/keyboard-shortcuts).

## Modes

### Plan

Plan mode is planning first: only Markdown files can be edited until you approve. That file-edit gate is independent of the permission mode (ask, auto, or always-approve). Enter with `/plan [description]` or `Shift+Tab`, and reopen a plan with `/view-plan`. See [Plan Mode](/build/features/plan-mode).

### Ask

Ask mode answers questions about your code without changing it. Grok can read and search the project, call MCP tools, and start [subagents](/build/features/subagents). File edits, deletes, and shell commands are refused, for subagents too, and neither auto nor always-approve lifts that. MCP tools are not restricted, so one that writes to an outside service can still run under your [permissions](/build/features/permissions). Enter and leave with `Shift+Tab`; status shows `ask`. Ask mode is separate from the Ask permission mode, which prompts before a tool call runs.

### Auto

Auto uses a classifier to auto-approve safe tools; dangerous ones may still prompt. Toggle with `/auto-review` or `Shift+Tab` when the feature is enabled. Full mode table: [Permissions](/build/features/permissions).

### Always-approve

Always-approve skips permission prompts for tool calls (`deny` rules and hooks still apply). Toggle with `/always-approve` or `Shift+Tab`, or start with `grok --always-approve`. Modes, allow/deny rules, and how they relate to the sandbox are under [Permissions](/build/features/permissions).

## Core TUI commands

The command palette groups session, context, model, and tool actions.

Use `/context` to check current context usage.

| Command | What it does |
| ------- | ------------ |
| `/quit` (alias `/exit`) | Quit the application |
| `/help` | Browse commands and keyboard shortcuts |
| `/home` | Return to the welcome screen |
| `/new` (alias `/clear`) | Start a new session |
| `/resume` | Resume a previous session |
| `/sessions` | Switch, rename, or close active sessions |
| `/fork` | Branch the current session into a peer agent |
| `/rename <title>` (alias `/title`) | Rename the current session |
| `/share` | Share the current session via URL |
| `/session-info` | Show session info |
| `/context` | View context usage |
| `/compact [context]` | Compact conversation history |
| `/rewind` | Rewind to a previous turn |
| `/export` | Export the conversation to a file or clipboard |
| `/copy [N]` | Copy the last (or Nth-latest) response to the clipboard |
| `/find` | Search the conversation scrollback |
| `/transcript` | View the full transcript in your pager (`$PAGER`) |
| `/model <name>` (alias `/m`) | Switch the active model |
| `/effort` | Set reasoning effort for the current model |
| `/always-approve` | Toggle always-approve mode |
| `/auto-review` | Toggle auto mode (classifier; when feature enabled) |
| `/plan [description]` | Enter plan mode |
| `/view-plan` | View the current plan |
| `/btw <question>` | Ask a side question without interrupting |
| `/loop [interval] <prompt>` | Run a prompt on a recurring interval—see [Background Tasks](/build/features/background-tasks) |
| `/imagine <prompt>` | Generate an image from a text description |
| `/imagine-video <prompt>` | Generate a video from a text description |
| `/tasks` | List background tasks, subagents, and scheduled tasks |
| `/create-workflow [description]` | Author and save a new workflow |
| `/workflow <name> [args]` | Start a workflow, list this session's runs with `runs`, or `stop` or `resume` a run |
| `/workflows` | Browse the workflows Grok found |
| `/deep-research <query>` | Run a background research workflow |
| `/queue` | List the prompts queued behind the running turn |
| `/dashboard` | Open the [Agent Dashboard](/build/features/dashboard) |
| `/settings` (alias `/config`) | Open the settings modal |
| `/theme [name]` (alias `/t`) | Switch the color theme |
| `/compact-mode` | Toggle denser UI layout |
| `/multiline` (alias `/ml`) | Toggle multiline input |
| `/vim-mode` | Toggle vim-style scrollback keybindings |
| `/timestamps <mode>` | Set which messages show the clock time: `off`, `minimal`, or `on` |
| `/density <level>` | Set how much of each tool call the transcript shows: `Detailed`, `Diff focus`, `Balanced`, `Grouped`, or `Compact` |
| `/terminal-setup` | Check terminal and clipboard setup |
| `/config-agents` (alias `/agents`) | Manage agent definitions |
| `/personas` | Manage personas |
| `/remember <note>` | Save a memory note |
| `/import-claude` | Open the Claude settings import modal |
| `/resume-claude [session]` | Continue from a Claude Code session: the newest one for this folder, or one you name by description or ID |
| `/resume-codex [session]` | Continue from a recent Codex session, the same way |
| `/feedback [text]` | Send feedback about the current session |
| `/release-notes` (alias `/changelog`) | View release notes for the current version |
| `/usage` | View credit usage or manage billing |
| `/privacy` | Show or toggle privacy and data-retention status |
| `/login`, `/logout` | Sign in, or sign out of the current account |
| `/hooks` | Open the unified extensions modal at the Hooks tab |
| `/plugins` | Open the unified extensions modal at the Plugins tab |
| `/marketplace` | Open the unified extensions modal at the Marketplace tab |
| `/skills` | Open the unified extensions modal at the Skills tab |
| `/mcps` (alias `/connectors`) | Open the unified extensions modal at the MCP tab |

`/hooks`, `/plugins`, `/marketplace`, `/skills`, and `/mcps` all open the same extensions modal—they pre-select a tab. A few commands appear only when their feature is available (for example `/imagine` and `/loop`).

## Shell-provided commands

| Command | What it does |
| ------- | ------------ |
| `/goal <objective>` | Work toward an objective until it is verified complete—see [Goals](#goals) |
| `/flush` | Flush conversation memory to disk now |
| `/memory` (alias `/mem`) | Browse, view, and manage your memories |
| `/dream` | Run memory consolidation |

## Skills as commands

Any user-invocable skill can also appear as a slash command, for example `/<skill-name>`.

If names collide, use the qualified form, such as `/local:commit`.

## Goals

`/goal` gives Grok an objective and lets it work toward it across many rounds, without you prompting each step. Goals work best for long-running, hard tasks with measurable success criteria.

### How it works

* **After every round**, Grok checks its progress and decides whether to keep working, stop because it needs something from you, or treat the goal as done.
* **When the goal looks done**, Grok audits its own work against the objective before it marks the goal complete.
* **If the goal stalls** for several rounds in a row, it pauses. `/goal resume` continues it.

### Writing a good goal

Say what "done" looks like, so there is something concrete to check the work against.

```text
/goal [objective]. Keep going until [verifiable end state].
```

**Weak:** no way to tell when it's done.

```text
/goal Migrate the auth module to the new API
```

**Strong:** clear finish line and limits.

```text
/goal Migrate auth to the new API until tests pass; keep public endpoints.
```

### Commands

| Command | What it does |
| ------- | ------------ |
| `/goal <objective>` | Start a goal. |
| `/goal` or `/goal status` | Show the goal, its status, tokens used, and time elapsed. |
| `/goal pause` | Pause the goal. A goal can't be removed, so this is how you stop one. |
| `/goal resume` | Continue a paused goal. |

## Workflows

Workflows orchestrate a bounded set of [subagents](/build/features/subagents) in the background: fan out work, verify, then return a result. They are on by default. A workflow is a JavaScript module. When you start a Rhai workflow (`.rhai`) by name, Grok converts it to a `.js` file beside it and starts that. If the start sets an agent budget under 1,024, Grok only converts it; run the command again to start it.

Create one with `/create-workflow` and describe what it should do. Grok saves the file as `.grok/workflows/<name>.js` in the project, or `~/.grok/workflows/<name>.js` for every project.

```text
/create-workflow Review the current branch for bugs, then verify each finding
```

Start a workflow with `/<name>` or `/workflow <name>`, followed by plain text or a JSON object. `/workflows` lists the workflows Grok found, and `/workflow runs` shows this session's runs, running and finished.

```text
/workflow review-changes --agent-budget 32 {"target":"origin/main...HEAD"}
/workflow runs
/workflow resume review-changes --agent-budget 64
/workflow stop review-changes
```

`/workflow stop <run>` ends a run for good, and runs can't be paused. `/workflow resume` continues only a run that paused at its agent budget (set with `--agent-budget N` when you start the workflow), and takes a higher budget.

`/deep-research <query>` starts a built-in research workflow. Disable the feature with `[workflows] enabled = false` in `~/.grok/config.toml`, or `GROK_WORKFLOWS=0`.
