# Build a feature prioritization grid

[All examples](../README.md) / [Advanced forms and survey logic](README.md) · **Creates files**

## Prompt

> Draft a poll with a short introduction, a randomized shortlist of up to two features, a priority matrix and a five-star overall rating.

## What to verify

The grid takes one answer per row. Check that a third shortlist selection is blocked. Randomize the shortlist only.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "form",
  "title": "Feature priorities",
  "operations": [
    {
      "op": "add",
      "type": "text",
      "props": {
        "title": "Roadmap input",
        "description": "Choose your top requests, then rate each area."
      },
      "key": "q0"
    },
    {
      "op": "add",
      "type": "checkboxes",
      "props": {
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
      "key": "q1"
    },
    {
      "op": "add",
      "type": "grid",
      "props": {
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
      "key": "q2"
    },
    {
      "op": "add",
      "type": "rating",
      "props": {
        "title": "Current experience",
        "max": 5
      },
      "key": "q3"
    }
  ]
}
```

Next → [Track a newsletter campaign with hidden fields](track-a-newsletter-campaign-with-hidden-fields.md)
