# Collect a speaker proposal with file uploads

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a speaker proposal form with a portfolio link, optional phone, session length from 10 to 45 minutes and one PDF or slide deck up to 10 MB.

## What to verify

Confirm the workspace supports file uploads before sharing. Test one allowed file and one unsupported format.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Speaker proposal",
  "operations": [
    {
      "op": "add",
      "type": "url",
      "props": {
        "title": "Portfolio"
      },
      "key": "q0"
    },
    {
      "op": "add",
      "type": "phone",
      "props": {
        "title": "Optional contact number"
      },
      "key": "q1"
    },
    {
      "op": "add",
      "type": "number",
      "props": {
        "title": "Minutes",
        "min": 10,
        "max": 45
      },
      "key": "q2"
    },
    {
      "op": "add",
      "type": "file",
      "props": {
        "title": "Slides",
        "accept": [
          "pdf",
          "presentation"
        ],
        "maxFiles": 1,
        "maxSize": 10
      },
      "key": "q3"
    }
  ]
}
```

Next → [Build a feature prioritization grid](build-a-feature-prioritization-grid.md)
