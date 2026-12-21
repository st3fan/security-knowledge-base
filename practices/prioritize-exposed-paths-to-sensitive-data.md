---
type: SecurityPractice
title: "Prioritize exposed paths to sensitive data"
description: "Trace paths from untrusted callers to privileged operations and sensitive stores."
tags: [threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.md"
    title: "OWASP — Attack Surface Analysis Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prioritize exposed paths to sensitive data

## When it applies

Interfaces differ in reachability and potential impact.

## What to check

Trace paths from untrusted callers to privileged operations and sensitive stores.
Review the most exposed paths first.
