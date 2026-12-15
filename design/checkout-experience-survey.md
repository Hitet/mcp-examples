# Checkout experience survey

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

A design team is revising a checkout form. Test comprehension with a keyboard and a small screen.

## Prompt

> Draft "Checkout experience survey" in Hitet. Require a 1–5 score for “How easy was correcting a mistake?”. Only below 4, ask “Where did you get stuck?” with Finding the error, Understanding the message, Saving the correction and Other as single-choice options. Ask everyone “What wording would have helped?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where did you get stuck?”. Once responses exist, compare the follow-up count with eligible respondents. Review free-text suggestions before changing labels.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Checkout experience survey",
  "publish": false,
  "questions": [
    {
      "title": "How easy was correcting a mistake?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Where did you get stuck?",
      "type": "choice",
      "options": [
        "Finding the error",
        "Understanding the message",
        "Saving the correction"
      ],
      "other": true,
      "show_if": {
        "question": "How easy was correcting a mistake?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What wording would have helped?"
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

**Next in this collection** · [Checkout validation flow](checkout-validation-flow.md)
