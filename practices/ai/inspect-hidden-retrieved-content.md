---
type: SecurityPractice
title: "Inspect hidden retrieved content"
description: "Compare model input with visible document text and exclude hidden or unauthorized content before inference."
tags: [ai, llm, injection, file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Inspect hidden retrieved content

## When it applies

Document extraction can expose instructions invisible to reviewers.

## What to check

Compare model input with visible document text and exclude hidden or unauthorized
content before inference.
