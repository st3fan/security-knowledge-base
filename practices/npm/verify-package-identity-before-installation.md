---
type: SecurityPractice
title: "Verify package identity before installation"
description: "Compare names, maintainers and repository links with trusted documentation before approving a dependency."
tags: [npm, dependencies, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md"
    title: "OWASP — Secure Coding with AI Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify package identity before installation

## When it applies

Similar or invented package names can resolve to unintended publishers.

## What to check

Compare names, maintainers and repository links with trusted documentation before
approving a dependency.
