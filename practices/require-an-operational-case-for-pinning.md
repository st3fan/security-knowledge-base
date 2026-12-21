---
type: SecurityPractice
title: "Require an operational case for pinning"
description: "Use pinning only for controlled native clients and servers with a secure update path and known future keys."
tags: [tls, mobile]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Pinning_Cheat_Sheet.md"
    title: "OWASP — Pinning Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Require an operational case for pinning

## When it applies

A stale pin can lock clients out after certificate changes.

## What to check

Use pinning only for controlled native clients and servers with a secure update path
and known future keys.
