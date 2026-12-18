# Mock interview feedback form

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

## Prompt

> Draft "Mock interview feedback form" in Hitet. Require a 1–5 score for “How clear was the candidate’s reasoning?”. Only below 4, ask “Where was more detail needed?” with Problem framing, Analysis, Recommendation and Other as single-choice options. Ask everyone “What follow-up question would help?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where was more detail needed?”. Once responses exist, compare the follow-up count with eligible respondents. Use feedback to choose one practice topic for the next session.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Mock interview feedback form",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How clear was the candidate’s reasoning?",
        "min": 1,
        "max": 5,
        "required": true
      },
      "key": "q0"
    },
    {
      "op": "add",
      "type": "choice",
      "props": {
        "title": "Where was more detail needed?",
        "options": [
          "Problem framing",
          "Analysis",
          "Recommendation"
        ],
        "other": true,
        "conditions": [
          {
            "question": "q0",
            "op": "lt",
            "value": "4"
          }
        ]
      },
      "key": "q1"
    },
    {
      "op": "add",
      "type": "long",
      "props": {
        "title": "What follow-up question would help?"
      },
      "key": "q2"
    }
  ]
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "FORM_ID",
  "detail": "full"
}
```

Next → [Remote job screening flowchart](remote-job-screening-flowchart.md)
