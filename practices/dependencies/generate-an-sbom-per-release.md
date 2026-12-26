---
type: SecurityPractice
title: "Generate an SBOM per release"
description: "Compare the released artifact’s components with its build-specific inventory and record gaps."
tags: [dependencies, supply-chain, cicd]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md"
    title: "OWASP — Dependency Graph & SBOM Best Practices Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Generate an SBOM per release

## When it applies

A repository inventory can differ from what actually shipped.

## What to check

Compare the released artifact’s components with its build-specific inventory and
record gaps.
