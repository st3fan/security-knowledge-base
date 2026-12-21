---
type: SecurityPractice
title: "Inspect package contents before publication"
description: "Review a dry-run package file listing and allowlist intended distribution files."
tags: [npm, dependencies, supply-chain, secrets]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Inspect package contents before publication

## When it applies

Local credentials may be bundled with a release.

## What to check

Review a dry-run package file listing and allowlist intended distribution files.
