# Event evaluation form

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

A community group is hosting a hybrid workshop. Rehearse remote participation before opening the room.

## Prompt

> Draft "Event evaluation form" in Hitet. Require a 1–5 score for “How easy was it to participate?”. Only below 4, ask “What limited participation?” with Audio quality, Pacing, Access to materials and Other as single-choice options. Ask everyone “What adjustment would help next time?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “What limited participation?”. Once responses exist, compare the follow-up count with eligible respondents. Compare remote and in-room feedback only if attendance mode was collected.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Event evaluation form",
  "publish": false,
  "questions": [
    {
      "title": "How easy was it to participate?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "What limited participation?",
      "type": "choice",
      "options": [
        "Audio quality",
        "Pacing",
        "Access to materials"
      ],
      "other": true,
      "show_if": {
        "question": "How easy was it to participate?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What adjustment would help next time?"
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

**Next in this collection** · [Hybrid event readiness flow](hybrid-event-readiness-flow.md)
