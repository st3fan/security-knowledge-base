---
type: SecurityPractice
title: "Verify XSS controls at the rendering boundary"
description: "Use harmless rendering fixtures to verify untrusted values remain inert in each output context."
tags: [xss, web, security-testing, output-encoding]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.md"
    title: "OWASP — XSS Filter Evasion Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Verify XSS controls at the rendering boundary

## When it applies

Input filters alone cannot account for all browser parsing contexts.

## What to check

Use harmless rendering fixtures to verify untrusted values remain inert in each
output context. Check the resulting DOM as well as the response text.
