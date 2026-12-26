---
type: SecurityPractice
title: "Protect database connection credentials"
description: "Check connection secrets come from restricted storage outside served content and version control."
tags: [data-storage, secrets, nosql]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Database_Security_Cheat_Sheet.md"
    title: "OWASP — Database Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NoSQL_Security_Cheat_Sheet.md"
    title: "OWASP — NoSQL Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Protect database connection credentials

## When it applies

Source files and public directories can disclose login details.

## What to check

Check connection secrets come from restricted storage outside served content and
version control.
