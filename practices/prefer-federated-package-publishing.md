---
type: SecurityPractice
title: "Prefer federated package publishing"
description: "Bind the registry’s trusted publisher to the approved workflow and remove obsolete static publish credentials."
tags: [npm, dependencies, supply-chain, oidc]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NPM_Security_Cheat_Sheet.md"
    title: "OWASP — NPM Security best practices"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prefer federated package publishing

## When it applies

A persistent publishing token can be reused outside the release job.

## What to check

Bind the registry’s trusted publisher to the approved workflow and remove obsolete
static publish credentials.
