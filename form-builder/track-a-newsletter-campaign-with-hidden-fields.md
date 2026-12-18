# Track a newsletter campaign with hidden fields

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Add a hidden utm_source field with direct as the fallback. Do not publish or change the current link.

## What to verify

Test a preview or authorized public URL with and without `utm_source=newsletter`. Use campaign labels only. Link values can be changed by respondents.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FORM_ID` with values from the selected file or prior results.

### 1. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "FORM_ID",
  "operations": [
    {
      "op": "add",
      "type": "hidden",
      "props": {
        "title": "Campaign source",
        "name": "utm_source",
        "default": "direct"
      },
      "key": "q0"
    }
  ]
}
```

Next → [Insert a follow-up and revise options safely](insert-a-follow-up-and-revise-options-safely.md)
