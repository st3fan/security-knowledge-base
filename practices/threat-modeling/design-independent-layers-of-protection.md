---
type: SecurityPractice
title: "Design independent layers of protection"
description: "Identify independent enforcement points and verify which protections remain if one layer fails."
tags: [threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Product_Design_Cheat_Sheet.md"
    title: "OWASP — Secure Product Design Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Design independent layers of protection

## When it applies

A single missing check can otherwise expose a critical asset.

## What to check

Identify independent enforcement points and verify which protections remain if one
layer fails.
