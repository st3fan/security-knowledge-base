---
type: SecurityPractice
title: "Isolate persistent agent memory"
description: "Check ownership on memory writes and retrieval."
tags: [ai, agents, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate persistent agent memory

## When it applies

Stored context can carry untrusted instructions across sessions.

## What to check

Check ownership on memory writes and retrieval. Verify another user cannot load the
stored context.
