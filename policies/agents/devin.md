---
---

# Devin Agent Policy

## Purpose

> **Scope:** Access contract for agents working on MERA-served collections through MCP

> **Key items:** read tools, write tools, script materialization, residual git boundary

## MCP-First Access

The MERA MCP surface is the primary access path for this collection.

Read documents through `search_knowledge_base` and `get_document` without any local checkout.

Read any other visible collection file - scripts, evaluations, templates, configuration - through `get_file`.

## Writes

Edit Markdown documents in place through `update_document` with exact-text replacement.

Create documents through `create_document`, append observations through `append_note`, and remove documents through `delete_document` only when the task requires it.

Propose larger rewrites through `propose_change` for human review.

## Script Execution

Run collection tooling by fetching the script through `get_file`, materializing it in local scratch, and executing it on your host.

The server never executes collection code.

## Residual Git Boundary

Branches, tags, submodule pin decisions, and non-Markdown edits still require git.

Everything else the collection needs for Markdown authoring and maintenance goes through MCP.
