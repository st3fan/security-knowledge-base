---
type: SecurityPractice
title: "Test access with peer identities"
description: "Create two users with the same role and different records."
tags: [authorization, security-testing]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Regression_Testing_Cheat_Sheet.md"
    title: "OWASP — Authorization Regression Testing Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md"
    title: "OWASP — Insecure Direct Object Reference Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Assessment_Cheat_Sheet.md"
    title: "OWASP — REST Assessment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Test access with peer identities

## When it applies

Role-only tests miss ownership failures.

## What to check

Create two users with the same role and different records. Verify each is denied
access to the other’s private records.
