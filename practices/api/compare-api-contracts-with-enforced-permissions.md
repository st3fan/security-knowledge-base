---
type: SecurityPractice
title: "Compare API contracts with enforced permissions"
description: "Generate authorization test cases from the API description and verify protected operations reject missing or inappropriate credentials."
tags: [api, security-testing, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Assessment_Cheat_Sheet.md"
    title: "OWASP — REST Assessment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Compare API contracts with enforced permissions

## When it applies

A published security scheme can differ from actual route enforcement.

## What to check

Generate authorization test cases from the API description and verify protected
operations reject missing or inappropriate credentials.
