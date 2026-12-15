# Build a feature prioritization grid

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a poll with a short introduction, a randomized shortlist of up to two features, a priority matrix and a five-star overall rating.

## What to verify

The grid takes one answer per row. Check that a third shortlist selection is blocked. Randomize the shortlist only.

## MCP arguments

Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_form`](https://github.com/Hitet/mcp/blob/main/docs/forms.md#create_form)

```json
{
  "title": "Feature priorities",
  "questions": [
    {
      "type": "text",
      "title": "Roadmap input",
      "description": "Choose your top requests, then rate each area."
    },
    {
      "type": "checkboxes",
      "title": "Top requests",
      "options": [
        "Search",
        "Export",
        "Comments"
      ],
      "shuffle": true,
      "min": 1,
      "max": 2,
      "required": true
    },
    {
      "type": "grid",
      "title": "Priority",
      "rows": [
        "Search",
        "Export",
        "Comments"
      ],
      "columns": [
        "Later",
        "Soon",
        "Now"
      ]
    },
    {
      "type": "rating",
      "title": "Current experience",
      "max": 5
    }
  ],
  "publish": false
}
```

**Next in this collection** · [Track a newsletter campaign with hidden fields](track-a-newsletter-campaign-with-hidden-fields.md)
