# Create a fresh survey report with AI insights

[All examples](../README.md) / [Survey results and response exports](README.md) · **Writes to Hitet**

## Prompt

> Check the response count. If there are at least three responses and AI is available, create a new report with themes and suggestions. Otherwise use a standard report.

## What to verify

Set insights to false for the fallback. Omit doc_id to preserve old reports. Review quoted answers and distinguish generated themes from measured counts.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "FORM_ID",
  "detail": "full"
}
```

### 2. [`export_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#export_form_responses)

```json
{
  "form_id": "FORM_ID",
  "to": "doc",
  "insights": true
}
```

Next → [Calculate survey results without exposing raw answers](calculate-survey-results-without-exposing-raw-answers.md)
