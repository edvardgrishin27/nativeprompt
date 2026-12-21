# Choose a model

Available on: Antigravity App, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE

Antigravity gives you access to leading frontier reasoning models from Google DeepMind and partner providers. You can switch models at any time and choose a thinking level (`Low`, `Medium`, `High`, or `Extra` on supported models) to balance response speed for quick edits against deeper multi-step reasoning for complex architecture and debugging tasks. To pair a top-tier planner model with a faster executor model in the same conversation, select [Orchestrator](#orchestrator).

## Select a model

You can select which reasoning model you want to use from the model selector menu under the conversation prompt box:

† Available with paid Google AI Pro plans or on trial with eligible premium devices. To switch to a paid Google AI Pro plan, [submit a request](https://one.google.com/support).

‡ In [Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise), Orchestrator only runs Gemini Carbon (High) as the planner paired with Gemini Hydrogen (High) as the executor; custom planner and executor selection is available on Google AI Pro and Google AI Ultra only.

Greyed-out models are shown for reference and require a paid Google AI Pro or Google AI Ultra plan. See [Plans](/docs/plans/) for details.

Most adjustable Gemini models offer `Low`, `Medium` (default), and `High` thinking levels. **Gemini Neon**, **Gemini Helium** (which defaults to `High`), and **Gemini Hydrogen** add a fourth level labeled **`Extra`** in the model selector, which sets the **Extra High** reasoning budget (`xhigh` in the [Antigravity CLI](/docs/cli/commands/effort), such as `--model gemini-4-neon-xhigh`, `--model gemini-helium-xhigh`, or `--effort xhigh`) when a task needs maximum reasoning depth.

Your choice of reasoning model persists between messages within a conversation. If you change the reasoning model while the agent is running, it continues to use the previously selected reasoning model until it completes its steps for that turn (or until you cancel the current execution).

## Reasoning model

For the core reasoning model, Antigravity offers leading frontier models. Availability depends on your plan:

| Model | Free & Google AI Plus | Google AI Pro | Google AI Ultra | Enterprise |
| --- | --- | --- | --- | --- |
| ![](/assets/image/icons/models/gemini.png)[Gemini Neon](/blog/gemini-4-neon-in-google-antigravity) | ❌ | ✅† | ✅ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini Carbon](/blog/gemini-4-carbon-in-google-antigravity) | ❌ | ✅† | ✅ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini Helium](/blog/gemini-helium-in-google-antigravity) | ✅ | ✅ | ✅ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini Hydrogen](/blog/gemini-4-hydrogen-in-google-antigravity) | ✅ | ✅ | ✅ | ✅ |
| [Orchestrator](/docs/models#orchestrator) | ❌ | ✅† | ✅ | ✅‡ |
| ![](/assets/image/icons/models/gemini.png)[Gemini Argon](/blog/gemini-4-argon-in-google-antigravity) | ❌ | ❌ | ❌ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini 3.8 Flash](/blog/gemini-3-8-flash-in-google-antigravity) | ❌ | ❌ | ❌ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini 3.7 Flash](/blog/gemini-3-7-flash-in-google-antigravity) | ❌ | ❌ | ❌ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini 3.6 Flash](/blog/gemini-3-6-flash-in-google-antigravity) | ❌ | ❌ | ❌ | ✅ |
| ![](/assets/image/icons/models/gemini.png)[Gemini 3.1 Pro](/blog/gemini-3-1-pro-in-google-antigravity) | ❌ | ❌ | ❌ | ✅ |
| ![](/assets/image/icons/models/claude.svg)Claude Sonnet 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |
| ![](/assets/image/icons/models/claude.svg)Claude Opus 5.5 (thinking)\*\* | ❌ | ✅\*\* | ✅ | ✅ |

\*\* Available on Google AI Pro for non-trial subscriptions only. To cancel your trial and switch to a paid Google AI Pro plan, [submit a request](https://one.google.com/support).

† Available with paid Google AI Pro plans or on trial with eligible premium devices. To switch to a paid Google AI Pro plan, [submit a request](https://one.google.com/support).

‡ In [Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise), Orchestrator only runs Gemini Carbon (High) as the planner paired with Gemini Hydrogen (High) as the executor; custom planner and executor selection is available on Google AI Pro and Google AI Ultra only.

To learn more about reasoning model rate limits—including differences between paid Google AI Pro plans and Google AI Pro trials—refer to the [plans page](/docs/plans). If you are using Antigravity with Gemini Enterprise, see [Supported models in Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise).

**Gemini Helium** is available on all plans and is the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts (**Gemini Hydrogen** also remains available on all plans). **Gemini Carbon** is included on paid Google AI Pro plans (and trials with eligible premium devices), Google AI Ultra, and Gemini Enterprise within the shared Gemini quota.

### Gemini Neon

**Gemini Neon** appears at the top of the model selector on every plan that includes it. It’s the default model for new conversations if you haven’t chosen a model; if you’ve already selected one, Antigravity keeps your selection. You can switch to any other model at any time.

*   **Thinking levels**: `Low`, `Medium` (default), `High`, and `Extra`. In the [Antigravity CLI](/docs/cli/commands/effort), these are `low`, `medium`, `high`, and `xhigh` (for example, `--model gemini-4-neon-xhigh`).
*   **Context window**: Up to 512K tokens.
*   **Availability**: Google AI Ultra, Google AI Pro (paid plans, or trials with eligible premium devices), and [Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise). Gemini Neon isn’t available on Free and Plus plans.
*   **Orchestrator**: On Google AI Ultra and Google AI Pro, select [Orchestrator](#orchestrator) to plan with Gemini Neon and hand implementation steps to a faster executor, or choose Gemini Neon as the executor itself (in Gemini Enterprise, Orchestrator only pairs Gemini Carbon with Gemini Hydrogen).

### Gemini Helium

**Gemini Helium** is Google’s fast, high-efficiency model built for focused execution, high-frequency coding workflows, and parallel subagent tasks. It’s the default model for Free, Google AI Plus, and standard Google AI Pro trial accounts, and is available on all plans.

*   **Thinking levels**: `Low`, `Medium`, `High` (default), and `Extra`. In the [Antigravity CLI](/docs/cli/commands/effort), these are `low`, `medium`, `high`, and `xhigh` (for example, `--model gemini-helium-xhigh`).
*   **Context window**: Up to 512K tokens.
*   **Availability**: All plans, including Free, Google AI Plus, Google AI Pro (trials and paid plans), Google AI Ultra, [Gemini Team plans](/docs/teams), [Google Workspace pay-as-you-go](/docs/workspace), and [Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise).
*   **Orchestrator**: On Google AI Ultra and Google AI Pro, select [Orchestrator](#orchestrator) to pair a larger planner model (such as Gemini 4 Neon or Gemini Carbon) with Gemini Helium as the executor model.

## Orchestrator

**Orchestrator** is a model selector option available on **Google AI Ultra**, **Google AI Pro** (paid plans, or trials with eligible premium devices), and **[Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise)** that pairs two models in a single conversation: a larger **orchestrator (planner) model** plans and reviews the work, while a faster **executor model** carries out searches, file edits, builds, and tests.

On **Google AI Ultra** and **Google AI Pro** in the **Antigravity App**, you can choose the orchestrator and executor models and their thinking levels under **Settings** > **Models** > **Orchestrator Settings**, or hover **Orchestrator** in the model selector to override the planner for a single conversation:

| Role | Responsibilities | Supported models |
| --- | --- | --- |
| **Orchestrator Model** (planner) | Explores the codebase, writes the plan, and reviews progress | [**Gemini Neon**](#gemini-neon) (default), [**Gemini Carbon**](/blog/gemini-4-carbon-in-google-antigravity), **Claude Opus 5.5** |
| **Executor Model** | Searches, edits files, runs builds and tests | [**Gemini Helium**](#gemini-helium), [**Gemini Hydrogen**](/blog/gemini-4-hydrogen-in-google-antigravity) (default), [**Gemini Neon**](#gemini-neon), **Claude Sonnet 5.5** |

Available models and thinking levels match your plan (refer to the [reasoning model table](#reasoning-model)). If you select **Gemini Neon** as both the orchestrator and executor at different thinking levels (for example, `High` for planning and `Low` for execution), Orchestrator hands off between them as usual; if you set both to the same thinking level, Antigravity runs that model directly without a separate hand-off. In the **Antigravity CLI** on Google AI Ultra and Google AI Pro, `/model` offers a single **Orchestrator** row where you can choose a **Planner** (and, in `v1.5.14+`, press Tab to choose an **Executor** and their effort levels).

Gemini Enterprise

In [Gemini Enterprise](/docs/business/models#supported-models-in-gemini-enterprise) (and with [Application Default Credentials](/docs/business/authentication#application-default-credentials-adc)), **Orchestrator** (`gemini-pro-orchestrator`) only runs **Gemini Carbon** (`High`) as the planner paired with **Gemini Hydrogen** (`High`) as the executor, and appears whenever both models are available to your account. The planner slide-out submenu, **Orchestrator Settings**, and `/model` **Planner** bar—including **Gemini Neon** and **Claude** options—are available only on Google AI Ultra and Google AI Pro.

Each planner and executor model is also available as a standalone option in the model selector, depending on your plan. Orchestrator coordinates them automatically, so you get top-tier planning quality while finishing faster and using fewer tokens than running the planner alone.

Orchestrator isn’t a router that classifies your prompt upfront and sends the whole request to a single model. Instead, both models collaborate within the same task and hand control back and forth as the work unfolds:

*   **The orchestrator model plans.** Each message you send starts with a read-only planning phase in which the planner explores the codebase, resolves ambiguities, and writes a concrete implementation plan, including the conditions that should trigger re-planning. If your message is a question, review, or explanation that doesn’t need changes, the planner answers it directly; for small follow-ups whose steps are already settled, it hands off a short plan right away.
*   **The executor model does the work.** Once the plan is ready, the executor (such as **Gemini Helium** or **Gemini Hydrogen**) takes over to search, apply file edits, write code, run builds and tests, and verify the results against the plan.
*   **Control returns when something unexpected happens.** If the executor runs into friction, such as a verification step that fails twice, an interface that behaves differently than expected, or a design choice the plan didn’t settle, it hands control back to the planner, which inspects the conversation state, repairs the plan, and hands execution back to the executor.
*   **The orchestrator model reviews progress.** On longer tasks, and whenever you send a message while the executor is working, the executor reports its progress to the planner, which checks what was done against the plan and then wraps up the completed task, continues the remaining steps, or updates the plan.

These hand-offs happen automatically within a single response, so you don’t need to switch models manually between planning and execution. To run every step on a single model, select that model directly in the model selector. Availability depends on your plan; refer to the [reasoning model table](#reasoning-model).

### Select Orchestrator

### Antigravity App

1.  Click the model selector under the conversation prompt box.
    
2.  Click **Orchestrator** to select it. On Google AI Ultra and Google AI Pro, clicking **Orchestrator** uses your active **Orchestrator Model** from **Settings** > **Models** > **Orchestrator Settings** (shown next to **Orchestrator**, such as `Gemini Neon Medium`), or you can hover **Orchestrator** to pick a planner model and thinking level for the current conversation only.
    

Selecting Orchestrator in the Antigravity App: open the model selector under the prompt box, hover the New badge on Orchestrator to view its summary, open the Orchestrator submenu to pick Gemini Carbon High as the planner for the conversation, and type a task.

To change the default **Orchestrator Model** and **Executor Model** used across new Orchestrator conversations, open **Settings** > **Models** and update **Orchestrator Settings**:

![Orchestrator Settings under Settings > Models in the Antigravity App, showing default Orchestrator Model and Executor Model selectors.](/assets/image/docs/models/orchestrator-settings-v3.png)

Like any other model, Orchestrator stays selected for the rest of the conversation until you choose a different model. Custom orchestrator and executor model selection in the App applies to local conversations.

### Antigravity CLI

Selecting Orchestrator in the Antigravity CLI: complete /model with Tab, highlight the Orchestrator row, use the Left and Right arrow keys on the Planner bar to choose Carbon, confirm with Enter, and check that /effort doesn't apply to it.

You can select Orchestrator in any of the following ways:

*   **Interactive picker**: Run `/model`, highlight **Orchestrator** (on Google AI Ultra and Google AI Pro, use ← / → to choose a **Planner**—and in `v1.5.14+`, press Tab to choose an **Executor** and their effort levels), and press Enter. Your choice persists across sessions.
    
*   **At startup**: Pass the model’s name or identifier when you launch the CLI or run it in [headless mode](/docs/cli/headless) (use `--model gemini-pro-orchestrator` in [Gemini Enterprise](/docs/business/models#selecting-models-and-thinking-levels)):
    
    ```bash
    agy --model "Orchestrator (Neon)"
    agy -p "Add input validation to the signup form and run the tests." --model "Orchestrator (Carbon)"
    ```
    

Run `agy models` to list every model identifier available to your account. Because Orchestrator planner and executor effort levels are configured inside `/model`, standalone `--effort` and `/effort` don’t apply to it; running `/effort` while Orchestrator is selected reports that effort isn’t adjustable for it, for example `Effort isn't adjustable for Orchestrator (Carbon).`

### When to use Orchestrator

*   **Orchestrator (recommended default)**: Most day-to-day development, such as feature work, bug fixes, refactoring, and multi-file debugging, where you want a top-tier planner model (such as Gemini Neon, Gemini Carbon, or Claude Opus 5.5) to plan and review the work while an executor model (Gemini Helium, Gemini Hydrogen, Gemini Neon, or Claude Sonnet 5.5) carries out implementation steps.
*   **Gemini Neon or Gemini Carbon**: Work where every intermediate step needs maximum reasoning depth on a single model, such as designing complex distributed systems from scratch, untangling subtle concurrency race conditions, or running multi-repository migrations.
*   **Gemini Helium or Gemini Hydrogen**: Fast, everyday coding and maintenance tasks where you don’t need a separate planning phase, such as package upgrades, code deduplication, scaffolding boilerplate, writing unit tests for well-defined functions, updating documentation, or generating quick scripts.

Orchestrator keeps a single agent in your conversation and hands off between planning and execution within each turn. To have multiple agents work in parallel or check each other’s work, use [subagents](/docs/subagents), [Swarm](/docs/swarm), [Boost](/docs/boost), or [Teamwork](/docs/teamwork).

## Bring your own Gemini API key

If you sign in with a personal Google Account in the desktop **Antigravity App** (`v2.38.0+`), you can add your own Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) to run Gemini models directly against the Gemini Developer API. Use this option when you want local conversation model usage billed directly to your Gemini API account instead of drawing from your Antigravity plan quota.

Availability

Personal Gemini API keys in **Settings** > **Models** are available for **personal Google Accounts** in the desktop **Antigravity App** (`v2.38.0+`) only. They aren’t available for Google Workspace, [Gemini Enterprise](/docs/business), [Pay As You Go](/docs/gemini-api), or managed enterprise accounts. To use a Gemini API key in the terminal instead, refer to [Using a Gemini API key in Antigravity CLI](/docs/install?tab=cli#using-a-gemini-api-key).

### Configure a Gemini API key in Antigravity App

To add a personal Gemini API key, do the following:

1.  Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey).
2.  Sign in to the desktop **Antigravity App** (`v2.38.0+`) with your personal Google Account.
3.  Open **Settings** > **Models** and locate the **API Keys** section above **Model Quota**.
4.  Paste your key into the **Gemini API Key** field, then press Enter or click outside the field to save it automatically. Press Esc to discard an unsaved draft.
5.  Click **Relaunch** next to the **Inactive — Relaunch to apply** notice (or restart Antigravity App manually). After relaunching, the status changes to **Active**.

![API Keys section under Settings > Models in Antigravity App showing an active masked Gemini API key above model quota cards.](/assets/image/docs/models/byok-api-keys-settings.png)

While your key is active, the model selector in local conversations displays **Using your Gemini API key** with a **Manage API Key** shortcut back to **Settings** > **Models** > **API Keys**:

![Antigravity App model selector menu when a personal Gemini API key is active, listing Gemini models with the Using your Gemini API key note and Manage API Key shortcut.](/assets/image/docs/models/byok-model-selector.png)

*   **Replace a saved key**: Paste the new key into **Gemini API Key**, press Enter (or click outside the field), and click **Relaunch** next to **Using previous key — Relaunch to update**.
*   **Switch back to your Antigravity plan quota**: There is no enable/disable toggle or per-conversation switch. Click the **Delete key** (trash) icon in the **Gemini API Key** field, then click **Relaunch** next to **Key still active — Relaunch to stop**. To use your API key again later, paste and save it again and relaunch.

### What uses your API key vs. your Antigravity plan

While a personal Gemini API key is active in **Antigravity App**, you stay signed in to your Google Account, and **your API key always takes precedence over your Antigravity plan** for supported local features. Antigravity doesn’t consume your plan quota first, and it doesn’t automatically fall back to your plan if your API key hits a rate limit, runs out of quota, or returns an authentication error—requests fail until you fix or replace the key, or delete it and relaunch.

Only local model inference and commit message generation route through your API key; other features continue using your Antigravity plan:

| Feature | Billing and routing when API key is active |
| --- | --- |
| **Local conversations (agent models)** | Your personal Gemini API key (Gemini Developer API pricing) |
| **Commit message generation** | Your personal Gemini API key (Gemini Developer API pricing) |
| **Cloud (remote) conversations** | Your Antigravity plan quota and full plan model list |
| **Voice mode, dictation, and other non-model features** | Your Antigravity plan quota |

### Key storage

Your Gemini API key is stored locally on your computer. The full key is write-only in Settings—after you save it, the input displays only a masked placeholder showing the last two characters:

*   **macOS and Windows**: Stored in your operating system’s credential manager or keychain under the `antigravity.byok` service.
*   **Linux**: Stored in a `0600` (owner read/write) file at `~/.config/antigravity/byok-secrets.json` (within your user configuration directory).

### Limitations

Keep the following limitations in mind when using a personal Gemini API key in **Antigravity App**:

*   **Personal Google Accounts only**: Not supported for Google Workspace, [Gemini Enterprise](/docs/business), [Pay As You Go](/docs/gemini-api), or enterprise-managed accounts. Organizations should use Gemini Enterprise or Pay As You Go on Google Cloud instead.
*   **Desktop Antigravity App (`v2.38.0+`) only**: The **API Keys** setting isn’t available on Antigravity Web, Android, IDE extensions, or CLI-launched web sessions. For CLI usage, set `modelProvider` and `GEMINI_API_KEY` as described in [Using a Gemini API key](/docs/install?tab=cli#using-a-gemini-api-key).
*   **Sign-in required**: Unlike Antigravity CLI, Antigravity App requires you to remain signed in to your personal Google Account so account settings, cloud conversations, and non-model features continue to work.
*   **Gemini models only for local conversations**: When your key is active, local conversations can only use Gemini models available on the Gemini Developer API. Third-party partner models (such as Claude and OpenAI models) are unavailable in local conversations until you delete the key and relaunch.
*   **Local conversations only**: [Remote (cloud) agents](/docs/remote-agents) always use your Antigravity plan quota and plan model catalog rather than your personal API key.
*   **No on/off toggle or automatic fallback**: Saving a key enables it at the next launch—there is no toggle to pause a saved key without deleting it, no per-conversation switch, and no automatic fallback to your Antigravity plan quota if the key hits a quota or rate limit or fails authentication. To switch back to your plan, delete the key and relaunch; to use the key again, re-enter it and relaunch.
*   **Relaunch required**: Saving, replacing, or deleting a key takes effect only after you relaunch Antigravity App (routing is locked in at startup).
*   **Not manageable over Remote Control**: Viewing API key status and saving or deleting keys are blocked over [Remote Control](/docs/remote-control).
*   **Machine-scoped storage**: A saved key is stored per OS user login rather than per Google Account, though it is only activated when you are signed in with an eligible personal Google Account.
*   **No custom endpoint URL in the App**: Antigravity App sends requests directly to the public Gemini Developer API. Custom Gemini-compatible base URLs (`GOOGLE_GEMINI_BASE_URL`) are supported in [Antigravity CLI](/docs/install?tab=cli#point-the-cli-to-a-custom-endpoint) only.
*   **Validation happens on use**: Keys aren’t tested when saved. If a key is invalid, revoked, or lacks access to a model, requests fail when you send a message. Check the key in [Google AI Studio](https://aistudio.google.com/apikey) or replace or delete it under **Settings** > **Models** > **API Keys**.

## Additional models

Antigravity uses other models for various parts of the stack that aren’t customizable:

*   **[Nano Banana 2](/blog/nano-banana-pro)**: Used by the generative image tool when the agent produces a UI mockup, generates images to populate a web page or application, creates system or architecture diagrams, or performs other generative image tasks.