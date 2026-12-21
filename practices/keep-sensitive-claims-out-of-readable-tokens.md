---
type: SecurityPractice
title: "Keep sensitive claims out of readable tokens"
description: "Inspect decoded claims and remove unnecessary private data."
tags: [jwt, authentication, privacy]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep sensitive claims out of readable tokens

## When it applies

A signature does not hide payload contents.

## What to check

Inspect decoded claims and remove unnecessary private data. Use an encrypted format
where confidentiality is required.
