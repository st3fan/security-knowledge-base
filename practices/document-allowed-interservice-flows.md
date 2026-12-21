---
type: SecurityPractice
title: "Document allowed interservice flows"
description: "Match source, destination, protocol and port to a documented service dependency and owner."
tags: [networking, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Network_Segmentation_Cheat_Sheet.md"
    title: "OWASP — Network segmentation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Document allowed interservice flows

## When it applies

Unreviewed firewall openings can outlive the application need.

## What to check

Match source, destination, protocol and port to a documented service dependency and
owner.
