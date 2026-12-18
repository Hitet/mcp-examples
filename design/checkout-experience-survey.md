# Checkout experience survey

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

## Prompt

> Draft "Checkout experience survey" in Hitet. Require a 1–5 score for “How easy was correcting a mistake?”. Only below 4, ask “Where did you get stuck?” with Finding the error, Understanding the message, Saving the correction and Other as single-choice options. Ask everyone “What wording would have helped?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where did you get stuck?”. Once responses exist, compare the follow-up count with eligible respondents. Review free-text suggestions before changing labels.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Checkout experience survey",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How easy was correcting a mistake?",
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
        "title": "Where did you get stuck?",
        "options": [
          "Finding the error",
          "Understanding the message",
          "Saving the correction"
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
        "title": "What wording would have helped?"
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

Next → [Checkout validation flow](checkout-validation-flow.md)
