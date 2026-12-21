---
type: SecurityPractice
title: "Verify message integrity across intermediaries"
description: "Where end-to-end integrity is required verify the recipient authenticates the relevant message elements before processing."
tags: [api, web, cryptography]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Service_Security_Cheat_Sheet.md"
    title: "OWASP — Web Service Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify message integrity across intermediaries

## When it applies

Transport security alone does not protect messages after a relay terminates the
connection.

## What to check

Where end-to-end integrity is required verify the recipient authenticates the
relevant message elements before processing.
