---
type: SecurityPractice
title: "Use accurate HTTP error status codes"
description: "Compare error mappings with actual failure classes and verify server faults never return success."
tags: [error-handling, api]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Error_Handling_Cheat_Sheet.md"
    title: "OWASP — Error Handling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Security_Cheat_Sheet.md"
    title: "OWASP — REST Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use accurate HTTP error status codes

## When it applies

Clients can mistake a failed operation for success.

## What to check

Compare error mappings with actual failure classes and verify server faults never
return success.
