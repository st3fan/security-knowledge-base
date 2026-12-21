---
type: SecurityPractice
title: "Separate conflicting duties"
description: "Compare role combinations with the required independence of request and approval."
tags: [threat-modeling, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Product_Design_Cheat_Sheet.md"
    title: "OWASP — Secure Product Design Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate conflicting duties

## When it applies

A single actor may be able to initiate and approve a critical operation.

## What to check

Compare role combinations with the required independence of request and approval.
Test a same-actor attempt.
