---
type: SecurityPractice
title: "Authenticate delegated agent requests"
description: "Verify the sending agent’s identity and delegated scope before honoring a request from another agent."
tags: [agents, ai, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authenticate delegated agent requests

## When it applies

An agent may mistake an untrusted message for a trusted peer instruction.

## What to check

Verify the sending agent’s identity and delegated scope before honoring a request
from another agent.
