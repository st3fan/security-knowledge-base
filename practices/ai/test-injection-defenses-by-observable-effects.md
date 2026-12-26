---
type: SecurityPractice
title: "Test injection defenses by observable effects"
description: "Assert protected data stays private and prohibited actions never execute in direct and indirect input tests."
tags: [ai, llm, injection, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test injection defenses by observable effects

## When it applies

A textual refusal can accompany an unintended tool call.

## What to check

Assert protected data stays private and prohibited actions never execute in direct
and indirect input tests.
