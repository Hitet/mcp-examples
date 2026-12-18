# Product requirements document

[All examples](../README.md) / [Product management](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Product requirements document". Goal: Help new editors publish a first page without a tutorial. Context: A blank editor hides the first useful action. Approach: Offer an editable sample and a blank starting point. Out of scope: Changing the billing funnel. End with these two unchecked review items: A new account can publish and remove a sample without touching another project. Compare first publication and seven-day return rates separately.

## What to verify

Confirm the document treats “Changing the billing funnel” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Product requirements document",
  "content": "## Goal\nHelp new editors publish a first page without a tutorial.\n\n## Context\nA blank editor hides the first useful action.\n\n## Approach\nOffer an editable sample and a blank starting point.\n\n## Out of scope\nChanging the billing funnel"
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "DOC_ID",
  "operations": [
    {
      "op": "add",
      "type": "markdown",
      "props": {
        "text": "## Review\n- [ ] A new account can publish and remove a sample without touching another project.\n- [ ] Compare first publication and seven-day return rates separately."
      }
    }
  ]
}
```

Next → [Sprint planning board](sprint-planning-board.md)
