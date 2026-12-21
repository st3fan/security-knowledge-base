---
type: SecurityPractice
title: "Separate retrieved instructions from agent policy"
description: "Treat retrieved text as data."
tags: [ai, agents, llm, injection, rag]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/RAG_Security_Cheat_Sheet.md"
    title: "OWASP — Retrieval-Augmented Generation (RAG) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate retrieved instructions from agent policy

## When it applies

External documents can contain commands the user never issued.

## What to check

Treat retrieved text as data. Test that it cannot change tool permissions or
override instructions.
