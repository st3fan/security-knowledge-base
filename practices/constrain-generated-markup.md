---
type: SecurityPractice
title: "Constrain generated markup"
description: "Restrict links and embedded resources in the renderer."
tags: [ai, llm, injection, web]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Constrain generated markup

## When it applies

Rendered model output can trigger external requests or active content.

## What to check

Restrict links and embedded resources in the renderer. Test generated markup before
display.
