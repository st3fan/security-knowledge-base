---
type: SecurityPractice
title: "Enforce deterministic package installation"
description: "Check a committed lockfile and verify clean CI installation fails when manifests disagree."
tags: [npm, dependencies, supply-chain, cicd]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md"
    title: "OWASP — Software Supply Chain Security"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce deterministic package installation

## When it applies

Developer and CI installs can resolve different versions.

## What to check

Check a committed lockfile and verify clean CI installation fails when manifests
disagree.
