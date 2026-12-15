# Mock interview feedback form

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

A job seeker is moving into product analytics. Keep employer requirements separate from personal preferences.

## Prompt

> Draft "Mock interview feedback form" in Hitet. Require a 1–5 score for “How clear was the candidate’s reasoning?”. Only below 4, ask “Where was more detail needed?” with Problem framing, Analysis, Recommendation and Other as single-choice options. Ask everyone “What follow-up question would help?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where was more detail needed?”. Once responses exist, compare the follow-up count with eligible respondents. Use feedback to choose one practice topic for the next session.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Mock interview feedback form",
  "publish": false,
  "questions": [
    {
      "title": "How clear was the candidate’s reasoning?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Where was more detail needed?",
      "type": "choice",
      "options": [
        "Problem framing",
        "Analysis",
        "Recommendation"
      ],
      "other": true,
      "show_if": {
        "question": "How clear was the candidate’s reasoning?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What follow-up question would help?"
    }
  ]
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "FORM_ID"
}
```

**Next in this collection** · [Remote job screening flowchart](remote-job-screening-flowchart.md)
