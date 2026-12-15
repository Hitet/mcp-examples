# Workshop exit ticket

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

An instructor is planning a short course on interpreting charts. Build practice around mistakes learners actually make.

## Prompt

> Draft "Workshop exit ticket" in Hitet. Require a 1–5 score for “How confident are you reading this chart?”. Only below 4, ask “Which skill needs practice?” with Reading units, Comparing values, Explaining changes and Other as single-choice options. Ask everyone “What example should we work through next?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which skill needs practice?”. Once responses exist, compare the follow-up count with eligible respondents. Use the answers to select a short opening exercise.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Workshop exit ticket",
  "publish": false,
  "questions": [
    {
      "title": "How confident are you reading this chart?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Which skill needs practice?",
      "type": "choice",
      "options": [
        "Reading units",
        "Comparing values",
        "Explaining changes"
      ],
      "other": true,
      "show_if": {
        "question": "How confident are you reading this chart?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What example should we work through next?"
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

**Next in this collection** · [Adaptive lesson flowchart](adaptive-lesson-flowchart.md)
