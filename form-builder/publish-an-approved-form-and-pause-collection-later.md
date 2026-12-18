# Publish an approved form and pause collection later

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Inspect the selected draft and wait for explicit approval before publishing. Return its respondent link. Only pause when I separately request it.

## What to verify

These calls represent separate moments. Verify the audience before publishing. Pausing retains the link. Using the unpublish action takes the form down.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "FORM_ID",
  "detail": "full"
}
```

### 2. [`publish_form`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#publish_form)

```json
{
  "action": "publish",
  "form_id": "FORM_ID"
}
```

### 3. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "FORM_ID",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "closedMessage": "Registration is full.",
        "closed": true
      }
    }
  ]
}
```

Next → [Event registration with conditional attendance](event-registration-with-conditional-attendance.md)
