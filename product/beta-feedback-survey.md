# Beta feedback survey

[All examples](../README.md) / [Product management](README.md) · **Creates files**

## Prompt

> Draft "Beta feedback survey" in Hitet. Require a 1–5 score for “How easy was it to publish your first page?”. Only below 4, ask “What slowed you down?” with Finding the editor, Choosing a template, Sharing the page and Other as single-choice options. Ask everyone “What did you expect to see instead?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What slowed you down?”. Once responses exist, compare the follow-up count with eligible respondents. Compare low scores with first-session obstacles before expanding.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Beta feedback survey",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How easy was it to publish your first page?",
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
        "title": "What slowed you down?",
        "options": [
          "Finding the editor",
          "Choosing a template",
          "Sharing the page"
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
        "title": "What did you expect to see instead?"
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

Next → [Feature rollout flowchart](feature-rollout-flowchart.md)
