# Create a fresh survey report with AI insights

[All examples](../README.md) / [Survey results and response exports](README.md) · **Writes to Hitet**

## Prompt

> Check the response count. If there are at least three responses and AI is available, create a new report with themes and suggestions. Otherwise use a standard report.

## What to verify

Set insights to false for the fallback. Omit doc_id to preserve old reports. Review quoted answers and distinguish generated themes from measured counts.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "FORM_ID"
}
```

### 2. [`export_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/responses.md#export_form_responses)

```json
{
  "form_id": "FORM_ID",
  "to": "doc",
  "insights": true
}
```

**Next in this collection** · [Calculate survey results without exposing raw answers](calculate-survey-results-without-exposing-raw-answers.md)
