# Developer experience survey

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

## Prompt

> Draft "Developer experience survey" in Hitet. Require a 1–5 score for “How easy was the staging rehearsal?”. Only below 4, ask “Where did you lose time?” with Local setup, Fixture loading, Interpreting differences and Other as single-choice options. Ask everyone “Which instruction was unclear?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where did you lose time?”. Once responses exist, compare the follow-up count with eligible respondents. Prioritize the slowest step shared by multiple engineers.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Developer experience survey",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How easy was the staging rehearsal?",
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
        "title": "Where did you lose time?",
        "options": [
          "Local setup",
          "Fixture loading",
          "Interpreting differences"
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
        "title": "Which instruction was unclear?"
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

Next → [Database migration decision flow](database-migration-decision-flow.md)
