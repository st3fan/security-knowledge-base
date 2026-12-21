---
type: SecurityPractice
title: "Revoke retired SSH credentials"
description: "Check revoked keys or certificates fail across applicable hosts and review stale authorized key entries."
tags: [ssh, infrastructure, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/SSH_Security_Cheat_Sheet.md"
    title: "OWASP — SSH Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Revoke retired SSH credentials

## When it applies

Lost keys can survive in scattered authorization files.

## What to check

Check revoked keys or certificates fail across applicable hosts and review stale
authorized key entries.
