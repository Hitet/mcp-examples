# Event registration with conditional attendance

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a registration form with name, email and attendance mode. Show an arrival page with date and time only for in-person guests.

## What to verify

Preview both modes. Remote guests must skip the arrival page. Use fictional contact details while testing.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Event registration",
  "operations": [
    {
      "op": "add",
      "type": "short",
      "props": {
        "title": "Name",
        "required": true
      },
      "key": "q0"
    },
    {
      "op": "add",
      "type": "email",
      "props": {
        "title": "Email",
        "required": true
      },
      "key": "q1"
    },
    {
      "op": "add",
      "type": "dropdown",
      "props": {
        "title": "Attendance",
        "options": [
          "Remote",
          "In person"
        ],
        "required": true
      },
      "key": "q2"
    },
    {
      "op": "add",
      "type": "section",
      "props": {
        "title": "Arrival",
        "conditions": [
          {
            "question": "q2",
            "value": "In person",
            "op": "is"
          }
        ]
      },
      "key": "q3"
    },
    {
      "op": "add",
      "type": "date",
      "props": {
        "title": "Arrival date"
      },
      "key": "q4"
    },
    {
      "op": "add",
      "type": "time",
      "props": {
        "title": "Arrival time"
      },
      "key": "q5"
    }
  ]
}
```

Next → [Collect a speaker proposal with file uploads](collect-a-speaker-proposal-with-file-uploads.md)
