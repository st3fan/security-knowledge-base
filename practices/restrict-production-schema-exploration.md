---
type: SecurityPractice
title: "Restrict production schema exploration"
description: "Review production introspection and interactive tooling against intended client access."
tags: [graphql, api, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GraphQL_Cheat_Sheet.md"
    title: "OWASP — GraphQL Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict production schema exploration

## When it applies

Development consoles can expose unnecessary schema details.

## What to check

Review production introspection and interactive tooling against intended client
access.
