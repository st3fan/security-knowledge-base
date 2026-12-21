---
type: SecurityPractice
title: "Disable external XML entity resolution"
description: "Disable external general and parameter entities and external DTD loading."
tags: [xml, ssrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md"
    title: "OWASP — XML External Entity Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_Security_Cheat_Sheet.md"
    title: "OWASP — XML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Disable external XML entity resolution

## When it applies

A parser can access local or network resources while expanding input.

## What to check

Disable external general and parameter entities and external DTD loading. Test
parsing performs no external access.
