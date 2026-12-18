# Newsletter reader poll

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

## Prompt

> Draft "Newsletter reader poll" in Hitet. Require a 1–5 score for “How useful was the comparison?”. Only below 4, ask “What should we expand?” with Pricing details, Setup examples, Migration tips and Other as single-choice options. Ask everyone “Which decision remains difficult?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What should we expand?”. Once responses exist, compare the follow-up count with eligible respondents. Use the top unanswered question for a follow-up article.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Newsletter reader poll",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How useful was the comparison?",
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
        "title": "What should we expand?",
        "options": [
          "Pricing details",
          "Setup examples",
          "Migration tips"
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
        "title": "Which decision remains difficult?"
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

Next → [Editorial approval diagram](editorial-approval-diagram.md)
