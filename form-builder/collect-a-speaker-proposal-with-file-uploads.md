# Collect a speaker proposal with file uploads

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a speaker proposal form with a portfolio link, optional phone, session length from 10 to 45 minutes and one PDF or slide deck up to 10 MB.

## What to verify

Confirm the workspace supports file uploads before sharing. Test one allowed file and one unsupported format.

## MCP arguments

Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Speaker proposal",
  "questions": [
    {
      "type": "url",
      "title": "Portfolio"
    },
    {
      "type": "phone",
      "title": "Optional contact number"
    },
    {
      "type": "number",
      "title": "Minutes",
      "min": 10,
      "max": 45
    },
    {
      "type": "file",
      "title": "Slides",
      "accept": [
        "pdf",
        "presentation"
      ],
      "max_files": 1,
      "max_size": 10
    }
  ],
  "publish": false
}
```

**Next in this collection** · [Build a feature prioritization grid](build-a-feature-prioritization-grid.md)
