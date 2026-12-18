# Standard operating procedure for sample review

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

## Prompt

> Write a Hitet doc called "Standard operating procedure for sample review". Goal: Make print sample reviews repeatable. Context: Different lighting conditions can lead to inconsistent evaluations. Approach: Compare labeled proofs against a reference sheet under the same lighting. Out of scope: Negotiating contract terms. End with these two unchecked review items: Two reviewers record independent results against the same criteria. Resolve differences before placing the pilot order.

## What to verify

Confirm the document treats “Negotiating contract terms” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Standard operating procedure for sample review",
  "content": "## Goal\nMake print sample reviews repeatable.\n\n## Context\nDifferent lighting conditions can lead to inconsistent evaluations.\n\n## Approach\nCompare labeled proofs against a reference sheet under the same lighting.\n\n## Out of scope\nNegotiating contract terms"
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
        "text": "## Review\n- [ ] Two reviewers record independent results against the same criteria.\n- [ ] Resolve differences before placing the pilot order."
      }
    }
  ]
}
```

Next → [Inventory replenishment board](inventory-replenishment-board.md)
