---
type: SecurityPractice
title: "Sandbox untrusted embedded content"
description: "Inspect iframe sandbox tokens and grant only capabilities needed by the embedded content."
tags: [web, javascript]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTML5_Security_Cheat_Sheet.md"
    title: "OWASP — HTML5 Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md"
    title: "OWASP — Third Party JavaScript Management Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Sandbox untrusted embedded content

## When it applies

Embedded documents can gain unwanted navigation or scripting capabilities.

## What to check

Inspect iframe sandbox tokens and grant only capabilities needed by the embedded
content.
