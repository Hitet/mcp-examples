# Calculate survey results without exposing raw answers

[All examples](../README.md) / [Survey results and response exports](README.md) · **Read only**

## Prompt

> Summarize my survey by question. Include counts, percentages and averages when available. Avoid raw quotes.

## What to verify

Use each question’s answer count as its denominator. Conditional questions may have fewer eligible respondents.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`get_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_form_responses)

```json
{
  "form_id": "FORM_ID",
  "summary": true
}
```

Next → [Read survey answers in batches](read-survey-answers-in-batches.md)
