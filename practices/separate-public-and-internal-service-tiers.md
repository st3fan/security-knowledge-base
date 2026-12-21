---
type: SecurityPractice
title: "Separate public and internal service tiers"
description: "Check routing between frontend, application and storage zones."
tags: [networking, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Network_Segmentation_Cheat_Sheet.md"
    title: "OWASP — Network segmentation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate public and internal service tiers

## When it applies

A public endpoint can become a direct path to backend storage.

## What to check

Check routing between frontend, application and storage zones. Verify public-facing
hosts cannot reach unrelated backend services.
