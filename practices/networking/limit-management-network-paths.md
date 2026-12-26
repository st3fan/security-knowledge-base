---
type: SecurityPractice
title: "Limit management network paths"
description: "Check each management tool reaches only the endpoints required for its role."
tags: [networking, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Network_Segmentation_Cheat_Sheet.md"
    title: "OWASP — Network segmentation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit management network paths

## When it applies

Deployment and monitoring systems often span several trust zones.

## What to check

Check each management tool reaches only the endpoints required for its role.
