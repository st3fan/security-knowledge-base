---
type: SecurityPractice
title: "Include transitive relationships in the SBOM"
description: "Verify component identifiers, resolved versions and dependency edges against the built package."
tags: [dependencies, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md"
    title: "OWASP — Dependency Graph & SBOM Best Practices Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.md"
    title: "OWASP — Software Supply Chain Security"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Include transitive relationships in the SBOM

## When it applies

A flat list can hide how a vulnerable component entered a build.

## What to check

Verify component identifiers, resolved versions and dependency edges against the
built package.
