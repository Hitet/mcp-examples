# Beta feedback survey

[All examples](../README.md) / [Product management](README.md) · **Creates files**

A team is testing a shorter onboarding path. Decide whether a faster first session actually helps people return.

## Prompt

> Draft "Beta feedback survey" in Hitet. Require a 1–5 score for “How easy was it to publish your first page?”. Only below 4, ask “What slowed you down?” with Finding the editor, Choosing a template, Sharing the page and Other as single-choice options. Ask everyone “What did you expect to see instead?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What slowed you down?”. Once responses exist, compare the follow-up count with eligible respondents. Compare low scores with first-session obstacles before expanding.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Beta feedback survey",
  "publish": false,
  "questions": [
    {
      "title": "How easy was it to publish your first page?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "What slowed you down?",
      "type": "choice",
      "options": [
        "Finding the editor",
        "Choosing a template",
        "Sharing the page"
      ],
      "other": true,
      "show_if": {
        "question": "How easy was it to publish your first page?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What did you expect to see instead?"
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

**Next in this collection** · [Feature rollout flowchart](feature-rollout-flowchart.md)
