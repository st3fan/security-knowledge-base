---
type: SecurityPractice
title: "Restrict database network reachability"
description: "Inspect bind addresses and firewall rules from outside the application network."
tags: [data-storage, networking, nosql]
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

# Restrict database network reachability

## When it applies

Public listeners expose the database beyond its clients.

## What to check

Inspect bind addresses and firewall rules from outside the application network.
