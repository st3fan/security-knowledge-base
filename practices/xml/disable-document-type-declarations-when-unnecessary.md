---
type: SecurityPractice
title: "Disable document type declarations when unnecessary"
description: "Inspect effective parser settings at every entry point."
tags: [xml, input-validation]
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

# Disable document type declarations when unnecessary

## When it applies

Untrusted XML can request entity processing before application validation.

## What to check

Inspect effective parser settings at every entry point. Verify a document containing
a forbidden declaration is rejected.
