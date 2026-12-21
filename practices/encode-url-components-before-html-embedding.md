---
type: SecurityPractice
title: "Encode URL components before HTML embedding"
description: "Encode each query component then apply attribute encoding to the constructed URL."
tags: [web, xss, output-encoding]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross Site Scripting Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Encode URL components before HTML embedding

## When it applies

Untrusted query values pass through both URL and markup parsers.

## What to check

Encode each query component then apply attribute encoding to the constructed URL.
