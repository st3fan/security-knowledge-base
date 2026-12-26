---
type: SecurityPractice
title: "Trace advisories to shipped versions"
description: "Query retained inventories by affected component and version and identify owners of impacted releases."
tags: [dependencies, supply-chain, vulnerability-management]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md"
    title: "OWASP — Dependency Graph & SBOM Best Practices Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Trace advisories to shipped versions

## When it applies

A newly disclosed issue may affect historical releases.

## What to check

Query retained inventories by affected component and version and identify owners of
impacted releases.
