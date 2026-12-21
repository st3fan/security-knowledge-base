---
type: SecurityPractice
title: "Review mobile SDK data sharing"
description: "Compare outgoing SDK fields and permissions with the documented purpose of each integration."
tags: [mobile, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Mobile_Application_Security_Cheat_Sheet.md"
    title: "OWASP — Mobile Application Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Review mobile SDK data sharing

## When it applies

Embedded libraries may transmit private device or account data.

## What to check

Compare outgoing SDK fields and permissions with the documented purpose of each
integration.
