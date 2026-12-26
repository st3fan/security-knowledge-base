---
type: SecurityPractice
title: "Bind values in ORM query languages"
description: "Inspect dynamic JPQL and HQL construction."
tags: [java, injection, sql]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Java_Security_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Injection_Prevention_in_Java_Cheat_Sheet.md"
    title: "OWASP — Java Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Query_Parameterization_Cheat_Sheet.md"
    title: "OWASP — Query Parameterization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — SQL Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind values in ORM query languages

## When it applies

An ORM still interprets concatenated query text.

## What to check

Inspect dynamic JPQL and HQL construction. Pass untrusted values through named or
positional parameter bindings.
