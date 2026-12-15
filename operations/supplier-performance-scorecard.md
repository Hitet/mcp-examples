# Supplier performance scorecard

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

A studio is choosing a print supplier for a small pilot. Keep evaluation criteria consistent between vendors.

## Prompt

> Draft "Supplier performance scorecard" in Hitet. Require a 1–5 score for “How closely did the sample meet expectations?”. Only below 4, ask “Which area needs attention?” with Print quality, Packaging, Delivery time and Other as single-choice options. Ask everyone “What difference did you observe?” as optional text. Keep it unpublished.

## What to verify

Preview scores 3 and 4. Only 3 should reveal “Which area needs attention?”. Once responses exist, compare the follow-up count with eligible respondents. Attach the sample reference in the internal review record.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Supplier performance scorecard",
  "publish": false,
  "questions": [
    {
      "title": "How closely did the sample meet expectations?",
      "type": "scale",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "title": "Which area needs attention?",
      "type": "choice",
      "options": [
        "Print quality",
        "Packaging",
        "Delivery time"
      ],
      "other": true,
      "show_if": {
        "question": "How closely did the sample meet expectations?",
        "op": "lt",
        "value": "4"
      }
    },
    {
      "type": "long",
      "title": "What difference did you observe?"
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

**Next in this collection** · [Vendor approval workflow](vendor-approval-workflow.md)
