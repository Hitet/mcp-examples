# Read survey answers in batches

[All examples](../README.md) / [Survey results and response exports](README.md) · **Read only**

## Prompt

> Read the oldest 25 responses. If there are more, continue once after the last response number. Report recurring topics without personal details.

## What to verify

The second call assumes the last number was 25. Use the observed number even if it differs from the batch size. Stop when there are no more answers.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/responses.md#get_form_responses)

```json
{
  "form_id": "FORM_ID",
  "limit": 25
}
```

### 2. [`get_form_responses`](https://github.com/Hitet/mcp/blob/main/docs/responses.md#get_form_responses)

```json
{
  "form_id": "FORM_ID",
  "limit": 25,
  "after": 25
}
```

**Next in this collection** · [Turn survey responses into a research wall](turn-survey-responses-into-a-research-wall.md)
