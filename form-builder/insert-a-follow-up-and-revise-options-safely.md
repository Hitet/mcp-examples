# Insert a follow-up and revise options safely

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Writes to Hitet**

## Prompt

> Read my survey. After Channel add a short question for newsletter readers. If Channel currently offers Search and Newsletter, add Referral without removing either.

## What to verify

Stop if the stored choices differ. Options replace the full set. Keep the trigger question before the follow-up.

## MCP arguments

Replace `FORM_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "FORM_ID"
}
```

### 2. [`add_form_questions`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#add_form_questions)

```json
{
  "form_id": "FORM_ID",
  "after": "Channel",
  "questions": [
    {
      "type": "short",
      "title": "Which newsletter?",
      "show_if": {
        "question": "Channel",
        "op": "is",
        "value": "Newsletter"
      }
    }
  ]
}
```

### 3. [`update_form_question`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#update_form_question)

```json
{
  "form_id": "FORM_ID",
  "question": "Channel",
  "options": [
    "Search",
    "Newsletter",
    "Referral"
  ]
}
```

**Next in this collection** · [Schedule a survey close and customize confirmation](schedule-a-survey-close-and-customize-confirmation.md)
