---
type: SecurityPractice
title: "Authorize graph edges and nodes"
description: "Request the same private object through a direct lookup and a nested resolver."
tags: [graphql, api, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize graph edges and nodes

## When it applies

A protected object may also be reachable through an indirect relationship.

## What to check

Request the same private object through a direct lookup and a nested resolver.
Verify consistent denial.
