# Add project notes as a tab

[All examples](../README.md) / [Editor and prototypes](README.md) · **Writes to Hitet**

## Prompt

> Add a notes page to the selected project and put it first.

## What to verify

Read the parent after creation. Replace both page IDs and include every other page before ordering. Stop if the list changed.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `PROJECT_ID`, `NOTES_ID`, `ORIGINAL_PAGE_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Project notes",
  "page_of": "PROJECT_ID",
  "content": "## Decisions\n\n## Open questions"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "PROJECT_ID"
}
```

### 3. [`manage_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#manage_file)

```json
{
  "id": "PROJECT_ID",
  "action": "order_pages",
  "pages": [
    "NOTES_ID",
    "ORIGINAL_PAGE_ID"
  ]
}
```

Next → [Place a product screenshot](image.md)
