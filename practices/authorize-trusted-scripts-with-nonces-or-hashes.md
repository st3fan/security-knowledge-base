---
type: SecurityPractice
title: "Authorize trusted scripts with nonces or hashes"
description: "Inspect enforced script policy."
tags: [web, csp, xss]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize trusted scripts with nonces or hashes

## When it applies

Broad script origins may permit unintended execution.

## What to check

Inspect enforced script policy. Use unpredictable per-response nonces for approved
dynamic scripts or hashes for fixed content.
