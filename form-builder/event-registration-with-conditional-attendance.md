# Event registration with conditional attendance

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a registration form with name, email and attendance mode. Show an arrival page with date and time only for in-person guests.

## What to verify

Preview both modes. Remote guests must skip the arrival page. Use fictional contact details while testing.

## MCP arguments

Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Event registration",
  "questions": [
    {
      "type": "short",
      "title": "Name",
      "required": true
    },
    {
      "type": "email",
      "title": "Email",
      "required": true
    },
    {
      "type": "dropdown",
      "title": "Attendance",
      "options": [
        "Remote",
        "In person"
      ],
      "required": true
    },
    {
      "type": "section",
      "title": "Arrival",
      "show_if": {
        "question": "Attendance",
        "value": "In person",
        "op": "is"
      }
    },
    {
      "type": "date",
      "title": "Arrival date"
    },
    {
      "type": "time",
      "title": "Arrival time"
    }
  ],
  "publish": false
}
```

**Next in this collection** · [Collect a speaker proposal with file uploads](collect-a-speaker-proposal-with-file-uploads.md)
