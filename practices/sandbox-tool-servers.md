---
type: SecurityPractice
title: "Sandbox tool servers"
description: "Review filesystem mounts, process privileges and network access for each server."
tags: [mcp, agents, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/MCP_Security_Cheat_Sheet.md"
    title: "OWASP — MCP (Model Context Protocol) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Sandbox tool servers

## When it applies

A local integration may inherit the user’s full environment.

## What to check

Review filesystem mounts, process privileges and network access for each server.
Test denial outside its scope.
