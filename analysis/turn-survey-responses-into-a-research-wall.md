# Turn survey responses into a research wall

[All examples](../README.md) / [Survey results and response exports](README.md) · **Writes to Hitet**

## Prompt

> Make a new whiteboard with a column per survey question and counts for choices.

## What to verify

Check that written answers are safe for the board audience. Use layout `responses` instead to keep each submission together.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`export_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#export_form_responses)

```json
{
  "form_id": "FORM_ID",
  "to": "board",
  "layout": "questions"
}
```

Next → [Convert requests into Kanban cards](convert-requests-into-kanban-cards.md)
