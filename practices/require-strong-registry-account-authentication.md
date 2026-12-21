---
type: SecurityPractice
title: "Require strong registry account authentication"
description: "Verify publishing accounts enforce multifactor authentication for sensitive operations."
tags: [npm, dependencies, supply-chain, mfa]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require strong registry account authentication

## When it applies

A compromised maintainer account can publish a malicious release.

## What to check

Verify publishing accounts enforce multifactor authentication for sensitive
operations.
