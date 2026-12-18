# Usability testing questionnaire

[All examples](../README.md) / [User research](README.md) · **Creates files**

## Prompt

> Draft "Usability testing questionnaire" in Hitet. Require a 1–5 score for “How easy was it to finish signup?”. Only below 4, ask “Which step was hardest?” with Finding signup, Entering details, Confirming subscription and Other as single-choice options. Ask everyone “What did you try next?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which step was hardest?”. Once responses exist, compare the follow-up count with eligible respondents. Separate difficulty finding the form from difficulty submitting it.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Usability testing questionnaire",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How easy was it to finish signup?",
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
        "title": "Which step was hardest?",
        "options": [
          "Finding signup",
          "Entering details",
          "Confirming subscription"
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
        "title": "What did you try next?"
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

Next → [Usability test flowchart](usability-test-flowchart.md)
