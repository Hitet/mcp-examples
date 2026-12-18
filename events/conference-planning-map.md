# Conference planning map

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Conference planning map". Use these branches: Venue (Seating plan, Signage); Remote audience (Live captions, Moderated chat); Speakers (Slide deadline, Sound check). Add a separate Review branch with the question “Which live task lacks a backup owner?”

## What to verify

Check for four first-level branches. "Moderated chat" should belong under "Remote audience". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Conference planning map",
  "content": "Conference planning map\n- Venue\n  - Seating plan\n  - Signage\n- Remote audience\n  - Live captions\n  - Moderated chat\n- Speakers\n  - Slide deadline\n  - Sound check",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "left"
      }
    }
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "MINDMAP_ID",
  "operations": [
    {
      "op": "add",
      "type": "outline",
      "props": {
        "text": "Review\n  Which live task lacks a backup owner?"
      }
    }
  ]
}
```

Next → [Event run of show](event-run-of-show.md)
