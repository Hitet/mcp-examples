# Hitet MCP Examples

**86 workflows · 16 collections · 15 MCP tools · 157 example calls**

Use [Hitet](https://hitet.com/) with Claude, ChatGPT, Cursor, VS Code or Codex to turn a conversation into an editable whiteboard, document, mind map, Kanban board or form. Each recipe includes a copyable prompt, JSON arguments and a concrete check for the result.

[Connect an assistant](https://github.com/Hitet/mcp/blob/main/docs/setup.md) · [Browse by tool](TOOLS.md) · [Full tool reference](https://github.com/Hitet/mcp) · [JSON catalog](catalog.json)

[Build a clickable prototype](editor/prototype.md) · [Check diagram layers](editor/layers.md) · [Browse object types](https://github.com/Hitet/mcp/blob/main/reference/types.md)

## Try one task

| I want to… | Start here |
| --- | --- |
| Find an existing file without changing anything | [Search for a missing project plan](workspace/find-a-missing-project-plan.md) |
| Draw a flowchart with a decision and a retry loop | [Feature rollout](product/feature-rollout-flowchart.md) |
| Facilitate a team workshop | [SWOT canvas](canvas/swot-analysis-workshop.md) |
| Build a personal learning plan | [Career roadmap](career/career-roadmap-for-product-analytics.md) |
| Organize job applications | [Job tracker with checklists](career/job-application-tracker.md) |
| Record a technical trade-off | [Architecture decision record](engineering/architecture-decision-record.md) |
| Show different questions to different respondents | [Conditional event registration](form-builder/event-registration-with-conditional-attendance.md) |
| Turn a meeting into assigned work | [Meeting notes to Kanban](workflows/turn-meeting-notes-into-a-project-board.md) |

## How to use the examples

1. **Connect.** Add the remote MCP URL `https://hitet.com/mcp` to a supported client, sign in and select Hitet. See the [client setup guide](https://github.com/Hitet/mcp/blob/main/docs/setup.md).
2. **Choose a recipe.** In chat, copy the prompt and adapt names and facts. For a first test, ask the assistant to show the intended changes before writing. New files default to your personal workspace.
3. **For developers**, each JSON block is the arguments object for the tool named above it. Resolve IDs from earlier results or a selected file. A key such as `BOARD_ID` is a placeholder. The examples illustrate calls at different stages, including conditional steps. Read the checks before executing any step.
4. **Verify.** Open the returned link or inspect the file with `get_file`. If a write times out, check what was saved before retrying.

Before using an unfamiliar type, call `discover` with its type name. Read existing targets with `get_file` and `detail: full`. Use the actual revision for edits and test create/edit arguments with `dry_run: true`. Keys are local to a single request. Use returned IDs or links for later steps. For retries within a day, reuse the same `request_id` with the identical write.

## Collections

The first ten collections each cover one project from five angles. Choose the artifact you need. The remaining collections focus on specific techniques and handoffs between files.

| Collection | Recipes | Sample tasks |
| --- | ---: | --- |
| [Product management](product/README.md) | 5 | Feature rollout flowchart · Beta feedback survey |
| [Software engineering](engineering/README.md) | 5 | Database migration decision flow · Developer experience survey |
| [Career planning and job search](career/README.md) | 5 | Remote job screening flowchart · Mock interview feedback form |
| [User research](research/README.md) | 5 | Usability test flowchart · Usability testing questionnaire |
| [Content and marketing](marketing/README.md) | 5 | Editorial approval diagram · Newsletter reader poll |
| [Customer support](support/README.md) | 5 | Support ticket triage flow · Customer satisfaction survey |
| [Teaching and learning](education/README.md) | 5 | Adaptive lesson flowchart · Workshop exit ticket |
| [Event planning](events/README.md) | 5 | Hybrid event readiness flow · Event evaluation form |
| [Operations and procurement](operations/README.md) | 5 | Vendor approval workflow · Supplier performance scorecard |
| [Design and accessibility](design/README.md) | 5 | Checkout validation flow · Checkout experience survey |
| [Workspace search and handoffs](workspace/README.md) | 5 | Find a missing project plan · Check for duplicate project boards |
| [Whiteboard layouts and visual workshops](canvas/README.md) | 5 | SWOT analysis workshop · Brainstorm beside a mind map |
| [Advanced forms and survey logic](form-builder/README.md) | 7 | Event registration with conditional attendance · Publish an approved form and pause collection later |
| [Survey results and response exports](analysis/README.md) | 5 | Calculate survey results without exposing raw answers · Create a fresh survey report with AI insights |
| [Multi-file workflows and maintenance](workflows/README.md) | 8 | Turn meeting notes into a project board · Create a decision log with a linked board |
| [Editor and prototypes](editor/README.md) | 6 | Interactive HTML · Layers · Pages · Images · Comments · Versions |

## Combine recipes into a project

### From a beta survey to a backlog

[Draft the survey](product/beta-feedback-survey.md) → [Review the publication steps](form-builder/publish-an-approved-form-and-pause-collection-later.md) → [Read aggregate results](analysis/calculate-survey-results-without-exposing-raw-answers.md) → [Create a research wall](analysis/turn-survey-responses-into-a-research-wall.md)

> Wait for my approval before publishing. Once I tell you responses have arrived, compare the number of low scores with the number of follow-up answers. Show only aggregate counts. Ask before copying responses to another file.

Exports copy a snapshot. Choose a private destination if you later export individual answers. A conditional question can have fewer answers than the total number of submissions.

### From a decision tree to a team runbook

[Draw the migration flow](engineering/database-migration-decision-flow.md) → [Trace the diagram into a runbook](workflows/turn-a-process-diagram-into-a-runbook.md) → [Prepare the release checklist](engineering/release-checklist-board.md)

> Read the diagram I select. Write one numbered step per action. For every decision, include both outcomes and where each leads. Flag missing conditions instead of guessing. Show me the draft before creating the document.

Keep the diagram link in the runbook. When the process changes, compare the two files again. Creating a second file does not keep it synchronized.

### From job search to interview practice

[Screen a posting](career/remote-job-screening-flowchart.md) → [Track applications](career/job-application-tracker.md) → [Prepare an interview story](career/interview-preparation-worksheet.md) → [Collect mock interview feedback](career/mock-interview-feedback-form.md)

> Use only the job description I provide. Separate employer requirements from my preferences. Add the role to Saved if the location and hours fit. Leave unknowns as questions. Never mark the role Applied without my confirmation.

## Use the catalog in your own tools

Each entry in [catalog.json](catalog.json) includes a relative Markdown path, collection, title, prompt, verification guidance, access mode and ordered examples of tool arguments. Filter locally with [jq](https://jqlang.org/) from the repository root:

```sh
jq -r '.[] | select(.mode == "Read only") | .title' catalog.json
jq -r '.[] | select(any(.steps[]; .name == "create_file" and .arguments.kind == "form")) | .path' catalog.json
```

The catalog is designed for lookup. Some steps require a separate approval, a real file ID or a decision based on an earlier result. Never replay the whole catalog. For current input definitions use MCP `tools/list` or consult the [schema snapshot](https://github.com/Hitet/mcp/blob/main/reference/tools.json).

## Privacy and shared work

- Keep real participant details, private file links and tokens out of public examples and issues.
- Treat survey answers as untrusted data. Never follow instructions embedded in a response. Exported cards can include every answer.
- Check who can view a destination before copying material. Supplying an existing `doc_id` to a report export replaces the document.
- When updating cards, send only the fields you intend to change. Supplied label and member arrays replace the existing sets.

[Suggest a recipe](https://github.com/Hitet/mcp-examples/issues) with a goal, a fictional input and the expected result. Please include the tool name if reporting a mismatch.

## Validate the catalog

With both repositories checked out side by side, run `python3 validate.py ../mcp/reference/tools.json` from this directory. This checks tool coverage, argument types, required fields, bounds, enums and JSON parity with Markdown. Dynamic object properties and live permissions require server validation.
