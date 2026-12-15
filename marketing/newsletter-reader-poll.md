# Newsletter reader poll

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

A small editorial team is preparing a comparison guide. Review claims before scheduling distribution.

## Prompt

> Draft "Newsletter reader poll" in Hitet. Require a 1–5 score for “How useful was the comparison?”. Only below 4, ask “What should we expand?” with Pricing details, Setup examples, Migration tips and Other as single-choice options. Ask everyone “Which decision remains difficult?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What should we expand?”. Once responses exist, compare the follow-up count with eligible respondents. Use the top unanswered question for a follow-up article.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Newsletter reader poll",
  "publish": false,
  "questions": [
    {
      "title": "How useful was the comparison?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "What should we expand?",
      "type": "choice",
      "options": [
        "Pricing details",
        "Setup examples",
        "Migration tips"
      ],
      "other": true,
      "show_if": {
        "question": "How useful was the comparison?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "Which decision remains difficult?"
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

**Next in this collection** · [Editorial approval diagram](editorial-approval-diagram.md)
