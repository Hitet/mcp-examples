# Event evaluation form

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

## Prompt

> Draft "Event evaluation form" in Hitet. Require a 1–5 score for “How easy was it to participate?”. Only below 4, ask “What limited participation?” with Audio quality, Pacing, Access to materials and Other as single-choice options. Ask everyone “What adjustment would help next time?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What limited participation?”. Once responses exist, compare the follow-up count with eligible respondents. Compare remote and in-room feedback only if attendance mode was collected.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Event evaluation form",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How easy was it to participate?",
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
        "title": "What limited participation?",
        "options": [
          "Audio quality",
          "Pacing",
          "Access to materials"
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
        "title": "What adjustment would help next time?"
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

Next → [Hybrid event readiness flow](hybrid-event-readiness-flow.md)
