---
type: SecurityPractice
title: "Validate mobile server certificates"
description: "Test a release build rejects unauthorized certificates and invalid hostnames."
tags: [mobile, tls]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Mobile_Application_Security_Cheat_Sheet.md"
    title: "OWASP — Mobile Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate mobile server certificates

## When it applies

Debug networking overrides can reach production.

## What to check

Test a release build rejects unauthorized certificates and invalid hostnames.
