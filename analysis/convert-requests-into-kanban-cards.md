# Convert requests into Kanban cards

[All examples](../README.md) / [Survey results and response exports](README.md) · **Writes to Hitet**

## Prompt

> Copy requests starting at response 51 to the Intake list on my selected board. Use the answer to Request title as the card name.

## What to verify

Confirm responses 1–50 are already imported. Each card contains all answers. One call adds at most 500 cards. Record the last imported number before repeating.

## MCP arguments

Replace `FORM_ID`, `KANBAN_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`export_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/responses.md#export_form_responses)

```json
{
  "form_id": "FORM_ID",
  "to": "kanban",
  "kanban_id": "KANBAN_ID",
  "list": "Intake",
  "from": 51,
  "title_question": "Request title"
}
```

**Next in this collection** · [Create a fresh survey report with AI insights](create-a-fresh-survey-report-with-ai-insights.md)
