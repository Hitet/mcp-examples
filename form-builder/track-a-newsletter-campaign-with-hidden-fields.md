# Track a newsletter campaign with hidden fields

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Add a hidden utm_source field with direct as the fallback. Do not publish or change the current link.

## What to verify

Test a preview or authorized public URL with and without `utm_source=newsletter`. Use campaign labels only. Link values can be changed by respondents.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`add_form_questions`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#add_form_questions)

```json
{
  "form_id": "FORM_ID",
  "questions": [
    {
      "type": "hidden",
      "title": "Campaign source",
      "name": "utm_source",
      "default": "direct"
    }
  ]
}
```

**Next in this collection** · [Insert a follow-up and revise options safely](insert-a-follow-up-and-revise-options-safely.md)
