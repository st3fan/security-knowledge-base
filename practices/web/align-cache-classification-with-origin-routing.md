---
type: SecurityPractice
title: "Align cache classification with origin routing"
description: "Test that intermediary rules never cache private dynamic responses based on path suffix alone."
tags: [web, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Cache_Security_Cheat_Sheet.md"
    title: "OWASP — Web Cache Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Align cache classification with origin routing

## When it applies

A path resembling a static file can return personalized content.

## What to check

Test that intermediary rules never cache private dynamic responses based on path
suffix alone.
