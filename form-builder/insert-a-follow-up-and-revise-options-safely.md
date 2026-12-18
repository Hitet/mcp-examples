# Insert a follow-up and revise options safely

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Read my survey. After Channel add a short question for newsletter readers. If Channel currently offers Search and Newsletter, add Referral without removing either.

## What to verify

Stop if the stored choices differ. Options replace the full set. Keep the trigger question before the follow-up.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID`, `CHANNEL_ID`, `SEARCH_ID`, `NEWSLETTER_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "FORM_ID",
  "detail": "full"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "FORM_ID",
  "operations": [
    {
      "op": "add",
      "type": "short",
      "props": {
        "title": "Which newsletter?",
        "conditions": [
          {
            "question": "CHANNEL_ID",
            "op": "is",
            "value": "Newsletter"
          }
        ]
      },
      "key": "q0",
      "place": {
        "near": "CHANNEL_ID",
        "side": "after"
      }
    },
    {
      "op": "update",
      "id": "CHANNEL_ID",
      "props": {
        "options": [
          {
            "id": "SEARCH_ID",
            "label": "Search"
          },
          {
            "id": "NEWSLETTER_ID",
            "label": "Newsletter"
          },
          "Referral"
        ]
      }
    }
  ]
}
```

Next → [Schedule a survey close and customize confirmation](schedule-a-survey-close-and-customize-confirmation.md)
