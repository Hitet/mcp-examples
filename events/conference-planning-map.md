# Conference planning map

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

A community group is hosting a hybrid workshop. Rehearse remote participation before opening the room.

## Prompt

> Create a standalone Hitet mind map titled "Conference planning map". Use these branches: Venue (Seating plan, Signage); Remote audience (Live captions, Moderated chat); Speakers (Slide deadline, Sound check). Add a separate Review branch with the question “Which live task lacks a backup owner?”

## What to verify

Check for four first-level branches. "Moderated chat" should belong under "Remote audience". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Conference planning map\n- Venue\n  - Seating plan\n  - Signage\n- Remote audience\n  - Live captions\n  - Moderated chat\n- Speakers\n  - Slide deadline\n  - Sound check",
  "layout": "left"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which live task lacks a backup owner?"
}
```

**Next in this collection** · [Event run of show](event-run-of-show.md)
