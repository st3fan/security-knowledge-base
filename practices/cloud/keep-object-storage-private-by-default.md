---
type: SecurityPractice
title: "Keep object storage private by default"
description: "Check account and bucket policies block public access and isolate deliberately public content."
tags: [cloud, infrastructure, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md"
    title: "OWASP — Cloud Architecture Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep object storage private by default

## When it applies

An inherited storage policy can publish customer files.

## What to check

Check account and bucket policies block public access and isolate deliberately
public content.
