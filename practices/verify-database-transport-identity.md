---
type: SecurityPractice
title: "Verify database transport identity"
description: "Require encrypted connections and certificate validation."
tags: [data-storage, tls, nosql]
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

# Verify database transport identity

## When it applies

Database connections can cross untrusted networks.

## What to check

Require encrypted connections and certificate validation. Test rejection of an
untrusted server.
