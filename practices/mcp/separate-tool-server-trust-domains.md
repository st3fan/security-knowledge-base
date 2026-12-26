---
type: SecurityPractice
title: "Separate tool server trust domains"
description: "Bind tool identity to its supplying server and keep credentials and results scoped to that connection."
tags: [mcp, agents, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/MCP_Security_Cheat_Sheet.md"
    title: "OWASP — MCP (Model Context Protocol) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate tool server trust domains

## When it applies

One integration may influence another server’s authorized work.

## What to check

Bind tool identity to its supplying server and keep credentials and results scoped
to that connection.
