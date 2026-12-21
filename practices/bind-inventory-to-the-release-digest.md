---
type: SecurityPractice
title: "Bind inventory to the release digest"
description: "Verify signed inventory evidence references the digest of the artifact under review."
tags: [dependencies, supply-chain]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md"
    title: "OWASP — Dependency Graph & SBOM Best Practices Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind inventory to the release digest

## When it applies

An authentic inventory can describe a different binary.

## What to check

Verify signed inventory evidence references the digest of the artifact under review.
