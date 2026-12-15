# Publish an approved form and pause collection later

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Inspect the selected draft and wait for explicit approval before publishing. Return its respondent link. Only pause when I separately request it.

## What to verify

These calls represent separate moments. Verify the audience before publishing. Pausing retains the link. Setting publish to false takes the form down.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "FORM_ID"
}
```

### 2. [`update_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#update_form)

```json
{
  "form_id": "FORM_ID",
  "publish": true
}
```

### 3. [`update_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#update_form)

```json
{
  "form_id": "FORM_ID",
  "settings": {
    "accepting": false,
    "closed_message": "Registration is full."
  }
}
```

**Next in this collection** · [Event registration with conditional attendance](event-registration-with-conditional-attendance.md)
