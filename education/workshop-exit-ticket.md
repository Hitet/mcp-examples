# Workshop exit ticket

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

## Prompt

> Draft "Workshop exit ticket" in Hitet. Require a 1–5 score for “How confident are you reading this chart?”. Only below 4, ask “Which skill needs practice?” with Reading units, Comparing values, Explaining changes and Other as single-choice options. Ask everyone “What example should we work through next?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which skill needs practice?”. Once responses exist, compare the follow-up count with eligible respondents. Use the answers to select a short opening exercise.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Workshop exit ticket",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How confident are you reading this chart?",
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
        "title": "Which skill needs practice?",
        "options": [
          "Reading units",
          "Comparing values",
          "Explaining changes"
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
        "title": "What example should we work through next?"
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

Next → [Adaptive lesson flowchart](adaptive-lesson-flowchart.md)
