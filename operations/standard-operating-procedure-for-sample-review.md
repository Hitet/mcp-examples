# Standard operating procedure for sample review

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

A studio is choosing a print supplier for a small pilot. Keep evaluation criteria consistent between vendors.

## Prompt

> Write a Hitet doc called "Standard operating procedure for sample review". Goal: Make print sample reviews repeatable. Context: Different lighting conditions can lead to inconsistent evaluations. Approach: Compare labeled proofs against a reference sheet under the same lighting. Out of scope: Negotiating contract terms. End with these two unchecked review items: Two reviewers record independent results against the same criteria. Resolve differences before placing the pilot order.

## What to verify

Confirm the document treats “Negotiating contract terms” as outside the scope. Leave both review items unchecked until verified.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Standard operating procedure for sample review",
  "markdown": "## Goal\nMake print sample reviews repeatable.\n\n## Context\nDifferent lighting conditions can lead to inconsistent evaluations.\n\n## Approach\nCompare labeled proofs against a reference sheet under the same lighting.\n\n## Out of scope\nNegotiating contract terms"
}
```

### 2. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Review\n- [ ] Two reviewers record independent results against the same criteria.\n- [ ] Resolve differences before placing the pilot order."
}
```

**Next in this collection** · [Inventory replenishment board](inventory-replenishment-board.md)
