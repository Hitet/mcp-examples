# Usability testing questionnaire

[All examples](../README.md) / [User research](README.md) · **Creates files**

Investigate why readers abandon a newsletter signup. Keep participant identities out of shared notes.

## Prompt

> Draft "Usability testing questionnaire" in Hitet. Require a 1–5 score for “How easy was it to finish signup?”. Only below 4, ask “Which step was hardest?” with Finding signup, Entering details, Confirming subscription and Other as single-choice options. Ask everyone “What did you try next?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which step was hardest?”. Once responses exist, compare the follow-up count with eligible respondents. Separate difficulty finding the form from difficulty submitting it.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Usability testing questionnaire",
  "publish": false,
  "questions": [
    {
      "title": "How easy was it to finish signup?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Which step was hardest?",
      "type": "choice",
      "options": [
        "Finding signup",
        "Entering details",
        "Confirming subscription"
      ],
      "other": true,
      "show_if": {
        "question": "How easy was it to finish signup?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What did you try next?"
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

**Next in this collection** · [Usability test flowchart](usability-test-flowchart.md)
