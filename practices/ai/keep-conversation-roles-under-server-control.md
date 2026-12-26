---
type: SecurityPractice
title: "Keep conversation roles under server control"
description: "Reconstruct conversation history from trusted state and reject client-supplied role escalation."
tags: [ai, llm, injection]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep conversation roles under server control

## When it applies

Clients can forge earlier messages or privileged instructions.

## What to check

Reconstruct conversation history from trusted state and reject client-supplied role
escalation.
