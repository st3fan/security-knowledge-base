---
type: SecurityPractice
title: "Enforce mutation permissions"
description: "Test mutations with read-only credentials and verify no persistent change occurs."
tags: [graphql, api, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Enforce mutation permissions

## When it applies

Permission to query an object does not imply permission to modify it.

## What to check

Test mutations with read-only credentials and verify no persistent change occurs.
