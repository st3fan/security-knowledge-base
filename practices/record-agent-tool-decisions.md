---
type: SecurityPractice
title: "Record agent tool decisions"
description: "Trace a tool call from the initiating principal through authorization to its outcome using correlated events."
tags: [ai, agents, logging, mcp]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/MCP_Security_Cheat_Sheet.md"
    title: "OWASP — MCP (Model Context Protocol) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Record agent tool decisions

## When it applies

Delegated actions can be difficult to attribute.

## What to check

Trace a tool call from the initiating principal through authorization to its outcome
using correlated events.
