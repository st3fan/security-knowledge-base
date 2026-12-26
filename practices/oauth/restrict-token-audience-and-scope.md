---
type: SecurityPractice
title: "Restrict token audience and scope"
description: "Compare requested scopes and intended resource server with actual operations and verify each recipient checks both."
tags: [oauth, authentication, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict token audience and scope

## When it applies

Broad access tokens can authorize unrelated resources.

## What to check

Compare requested scopes and intended resource server with actual operations and
verify each recipient checks both.
