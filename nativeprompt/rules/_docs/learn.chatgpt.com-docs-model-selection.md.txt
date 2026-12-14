# Model selection

> For the complete documentation index, see [llms.txt](https://learn.chatgpt.com/llms.txt). Markdown versions of documentation pages are available by appending `.md` to the page URL.

## Meet the models

- **GPT-6.3 Astra** (Coding, design, and research). Extend an existing app, turn a sketch into a 3D model, or test a study’s assumptions with code.
- **GPT-6.2 Sol** (Efficient everyday work). Write and test code, draft clear documents, and complete multistep workflows across apps.
- **GPT-6.1 Terra** (Visual reasoning and computer use). Navigate desktop apps, write concise summaries, and fix narrowly scoped bugs.
- **GPT-6 Luna** (Frequent, bounded tasks). Edit existing files, extract fields, and triage routine requests.

Availability, tools, reasoning settings, and usage limits differ by product and
model version. Check the [models available in ChatGPT](https://learn.chatgpt.com/docs/models) or the
[API model catalog](https://developers.openai.com/api/docs/models).








## How to think about models and reasoning effort






- For most tasks in ChatGPT Work or Codex, start with **GPT-6.2 Sol**.
- If **GPT-6.3 Astra** appears in your model picker, try it for complex projects. For example, ask it to build a screen from a mockup and test how it works in your app.
- Use **GPT-6 Luna** for small, repeatable tasks, especially simple automations that run frequently.
- Choose **GPT-6.1 Terra** when the task requires visual reasoning, such as navigating browser or desktop apps.

If your picker shows **Light**, use it for the **Low** effort suggestions below.




You can find more details on recommended tasks per model and reasoning effort below.

1. **GPT-6 Luna · Low**

   Making small edits to files and extracting fields when the expected result is clear.

2. **GPT-6 Luna · Extra high**

   Finding updates across apps, prioritizing follow-ups, and solving problems with clear constraints.

3. **GPT-6.1 Terra · Medium**

   Navigating desktop apps, updating records, and making focused fixes you can verify.

4. **GPT-6.2 Sol · Medium**

   Fixing bugs and adding features in an existing codebase, or drafting documents for review.

5. **GPT-6.2 Sol · Extra high**

   Working through multistep tasks that need testing and revision along the way.

6. **GPT-6.3 Astra · Low**

   Turning a clear brief into polished work that follows your existing style and conventions.

7. **GPT-6.3 Astra · Medium**

   Revising an app to match a mockup while keeping its existing features working.

8. **GPT-6.3 Astra · Extra high**

   Comparing conflicting studies and testing which assumptions could change your decision.

**Model strengths**

Ratings are estimates drawn on benchmarks and task reviews.

Models ordered by estimated fit for each type of work

| Type of work | Models from strongest fit to weakest fit |
| --- | --- |
| 3D and design | GPT-6.3 Astra (estimate), GPT-6.2 Sol (estimate), GPT-6.1 Terra (estimate), GPT-6 Luna (estimate) |
| Software engineering | GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna |
| Data analysis | GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna |
| Creating deliverables | GPT-6.3 Astra (estimate), GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna |
| Computer use | GPT-6.3 Astra (estimate), GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna |
| Research decisions | GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna |

## Find the right model for your workflow

Choose a task and a priority to see a suggested model and reasoning effort.

**Creating deliverables**

| Task | Get more usage | Balanced | Higher quality outputs |
| --- | --- | --- | --- |
| Make small edits to existing files | GPT-6 Luna · Low | GPT-6 Luna · Medium | GPT-6 Luna · High |
| Create slides or spreadsheets | GPT-6 Luna · High | GPT-6.2 Sol · High | GPT-6.3 Astra · High |
| Adapt existing content | GPT-6.1 Terra · Medium | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High |
| Create a coordinated set of files from input data | GPT-6.1 Terra · High | GPT-6.2 Sol · High | GPT-6.3 Astra · High |
| Turn source material into a final output | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High | GPT-6.3 Astra · High |
| Create a high-quality, complex deliverable | GPT-6.2 Sol · High | GPT-6.3 Astra · High | GPT-6.3 Astra · Extra high |
| Other | GPT-6.1 Terra · Medium | GPT-6.2 Sol · Medium | GPT-6.3 Astra · Medium |

**Also consider** GPT-6.1 Terra · Medium for “Adapt existing content” (Balanced, Higher quality outputs). For concise rewriting from supplied material. Compare audience fit, voice, and useful detail.

**Software engineering**

| Task | Get more usage | Balanced | Higher quality outputs |
| --- | --- | --- | --- |
| Fix a well-scoped bug | GPT-6 Luna · Low | GPT-6.1 Terra · Low | GPT-6.2 Sol · Low |
| Update or debug existing software | GPT-6.1 Terra · Medium | GPT-6.2 Sol · Medium | GPT-6.3 Astra · Extra high |
| Build application features | GPT-6.2 Sol · Low | GPT-6.2 Sol · Medium | GPT-6.3 Astra · Extra high |
| Migrate an app or service | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High | GPT-6.3 Astra · Extra high |
| Build polished applications | GPT-6.2 Sol · Medium | GPT-6.3 Astra · Medium | GPT-6.3 Astra · Extra high |
| Other | GPT-6.2 Sol · Low | GPT-6.2 Sol · Medium | GPT-6.3 Astra · Extra high |

**3D and design**

| Task | Get more usage | Balanced | Higher quality outputs |
| --- | --- | --- | --- |
| Design a page or interface | GPT-6.3 Astra · Medium | GPT-6.3 Astra · High | GPT-6.3 Astra · Extra high |
| Create editable 3D models | GPT-6.2 Sol · High | GPT-6.3 Astra · Medium | GPT-6.3 Astra · Extra high |
| Animate a 3D model | GPT-6.3 Astra · Medium | GPT-6.3 Astra · Extra high | GPT-6.3 Astra · Max |
| Build interactive 3D experiences | GPT-6.2 Sol · Extra high | GPT-6.3 Astra · High | GPT-6.3 Astra · Extra high |
| Other | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High | GPT-6.3 Astra · Extra high |

**Research & analysis**

| Task | Get more usage | Balanced | Higher quality outputs |
| --- | --- | --- | --- |
| Analyze data and solve problems | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High | GPT-6.3 Astra · Extra high |
| Organize information and prioritize work | GPT-6 Luna · Medium | GPT-6.1 Terra · Medium | GPT-6.1 Terra · High |
| Search documents, messages, and emails | GPT-6 Luna · Medium | GPT-6 Luna · High | GPT-6 Luna · Extra high |
| Research decisions and verify facts | GPT-6.2 Sol · Medium | GPT-6.2 Sol · High | GPT-6.3 Astra · Extra high |
| Other | GPT-6.1 Terra · Medium | GPT-6.2 Sol · Medium | GPT-6.2 Sol · Extra high |

**Computer use**

| Task | Get more usage | Balanced | Higher quality outputs |
| --- | --- | --- | --- |
| Find visible controls in an app | GPT-6.1 Terra · Low | GPT-6.1 Terra · Medium | GPT-6.2 Sol · High |
| Update specified records in an app | GPT-6.1 Terra · Low | GPT-6.1 Terra · Medium | GPT-6.2 Sol · High |
| Test an app or website | GPT-6.1 Terra · Medium | GPT-6.1 Terra · High | GPT-6.2 Sol · High |
| Other | GPT-6.1 Terra · Low | GPT-6.1 Terra · Medium | GPT-6.2 Sol · High |

## Experiment

Treat the guidance on this page as a starting point. The best way to find the right
model for your workflow is to experiment with different models and reasoning
settings to see what works.

Start by considering:

- **How often does your workflow run?** A frequent automation makes usage and cost
  add up faster than an occasional project.
- **How quickly do you need the result?** A task you're waiting on may need a
  faster setting than one that runs overnight.
- **How will you use the output?** A draft for your review may need less polish
  than something you'll share externally.
- **How important is the quality of the result?** Depending on your use case or
  industry, you might want to use a stronger model to put an emphasis on quality.

If you can, experiment using the same inputs to compare results and keep the
lightest setting that meets your quality bar.

Try the same model at two reasoning settings on a few tasks you do often.
Which setting gets you to a usable result sooner, including the time you spend
checking and editing it?

Whenever a new model comes out, try revisiting your previous settings.