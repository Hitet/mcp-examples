# Schedule a survey close and customize confirmation

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> On the selected draft, cap submissions at 75, show progress, close at 18:00 UTC on May 1, 2027 and offer email receipts. Leave publication unchanged.

## What to verify

Replace the example timestamp. Collect email only if appropriate for this survey. A browser restriction cannot establish unique identity.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "FORM_ID",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "limit": 75,
        "progress": true,
        "closeAt": "2027-05-01T18:00:00Z",
        "collectEmail": true,
        "sendCopy": true,
        "confirmation": "Thanks for taking part.",
        "oncePerBrowser": true,
        "submitLabel": "Send feedback"
      }
    }
  ]
}
```

Next → [Publish an approved form and pause collection later](publish-an-approved-form-and-pause-collection-later.md)
