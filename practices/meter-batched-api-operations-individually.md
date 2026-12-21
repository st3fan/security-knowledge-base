---
type: SecurityPractice
title: "Meter batched API operations individually"
description: "Verify quotas count operations inside batches and aliases rather than counting only HTTP envelopes."
tags: [graphql, api, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Meter batched API operations individually

## When it applies

A single request can conceal many independent actions.

## What to check

Verify quotas count operations inside batches and aliases rather than counting only
HTTP envelopes.
