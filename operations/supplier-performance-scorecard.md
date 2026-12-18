# Supplier performance scorecard

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

## Prompt

> Draft "Supplier performance scorecard" in Hitet. Require a 1–5 score for “How closely did the sample meet expectations?”. Only below 4, ask “Which area needs attention?” with Print quality, Packaging, Delivery time and Other as single-choice options. Ask everyone “What difference did you observe?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which area needs attention?”. Once responses exist, compare the follow-up count with eligible respondents. Attach the sample reference in the internal review record.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Supplier performance scorecard",
  "operations": [
    {
      "op": "add",
      "type": "scale",
      "props": {
        "title": "How closely did the sample meet expectations?",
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
        "title": "Which area needs attention?",
        "options": [
          "Print quality",
          "Packaging",
          "Delivery time"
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
        "title": "What difference did you observe?"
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

Next → [Vendor approval workflow](vendor-approval-workflow.md)
