# Customer satisfaction survey

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

## Prompt

> Draft "Customer satisfaction survey" in Hitet. Require a 1–5 score for “How helpful was the reply?”. Only below 4, ask “What was missing?” with Clear steps, Timely reply, Working solution and Other as single-choice options. Ask everyone “What would have resolved the issue sooner?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What was missing?”. Once responses exist, compare the follow-up count with eligible respondents. Compare reply quality with resolution quality.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Customer satisfaction survey",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How helpful was the reply?",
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
        "title": "What was missing?",
        "options": [
          "Clear steps",
          "Timely reply",
          "Working solution"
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
        "title": "What would have resolved the issue sooner?"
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

Next → [Support ticket triage flow](support-ticket-triage-flow.md)
