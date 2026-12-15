# Developer experience survey

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

A reporting service is switching to a new data store. Keep the release reversible until output matches.

## Prompt

> Draft "Developer experience survey" in Hitet. Require a 1–5 score for “How easy was the staging rehearsal?”. Only below 4, ask “Where did you lose time?” with Local setup, Fixture loading, Interpreting differences and Other as single-choice options. Ask everyone “Which instruction was unclear?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Where did you lose time?”. Once responses exist, compare the follow-up count with eligible respondents. Prioritize the slowest step shared by multiple engineers.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Developer experience survey",
  "publish": false,
  "questions": [
    {
      "title": "How easy was the staging rehearsal?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Where did you lose time?",
      "type": "choice",
      "options": [
        "Local setup",
        "Fixture loading",
        "Interpreting differences"
      ],
      "other": true,
      "show_if": {
        "question": "How easy was the staging rehearsal?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "Which instruction was unclear?"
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

**Next in this collection** · [Database migration decision flow](database-migration-decision-flow.md)
