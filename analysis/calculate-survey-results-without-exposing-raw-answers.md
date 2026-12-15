# Calculate survey results without exposing raw answers

[All examples](../README.md) / [Survey results and response exports](README.md) · **Read only**

## Prompt

> Summarize my survey by question. Include counts, percentages and averages when available. Avoid raw quotes.

## What to verify

Use each question’s answer count as its denominator. Conditional questions may have fewer eligible respondents.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/responses.md#get_form_responses)

```json
{
  "form_id": "FORM_ID",
  "summary": true
}
```

**Next in this collection** · [Read survey answers in batches](read-survey-answers-in-batches.md)
