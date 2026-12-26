---
type: SecurityPractice
title: "Prepare a pipeline incident response plan"
description: "Verify responders can identify affected runs, contain execution and revoke exposed credentials."
tags: [github-actions, cicd, incident-response]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prepare a pipeline incident response plan

## When it applies

A compromised workflow can affect releases and credentials.

## What to check

Verify responders can identify affected runs, contain execution and revoke exposed
credentials.
