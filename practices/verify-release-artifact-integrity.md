---
type: SecurityPractice
title: "Verify release artifact integrity"
description: "Check the deployed artifact against trusted build evidence before promotion."
tags: [cicd, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/CI_CD_Security_Cheat_Sheet.md"
    title: "OWASP — CI/CD Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md"
    title: "OWASP — Infrastructure as Code Security Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md"
    title: "OWASP — Software Supply Chain Security"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify release artifact integrity

## When it applies

An artifact may change between build and deployment.

## What to check

Check the deployed artifact against trusted build evidence before promotion.
