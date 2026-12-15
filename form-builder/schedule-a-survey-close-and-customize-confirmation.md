# Schedule a survey close and customize confirmation

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> On the selected draft, cap submissions at 75, show progress, close at 18:00 UTC on May 1, 2027 and offer email receipts. Leave publication unchanged.

## What to verify

Replace the example timestamp. Collect email only if appropriate for this survey. A browser restriction cannot establish unique identity.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`update_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#update_form)

```json
{
  "form_id": "FORM_ID",
  "settings": {
    "limit": 75,
    "progress": true,
    "close_at": "2027-05-01T18:00:00Z",
    "collect_email": true,
    "send_copy": true,
    "confirmation": "Thanks for taking part.",
    "once_per_browser": true,
    "submit_label": "Send feedback"
  }
}
```

**Next in this collection** · [Publish an approved form and pause collection later](publish-an-approved-form-and-pause-collection-later.md)
