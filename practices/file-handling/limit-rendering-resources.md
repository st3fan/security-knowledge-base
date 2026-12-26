---
type: SecurityPractice
title: "Limit rendering resources"
description: "Set execution and output budgets."
tags: [file-handling, resource-limits]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md"
    title: "OWASP — Server-Side Document and Media Rendering Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Limit rendering resources

## When it applies

Small inputs may expand into large images or lengthy conversions.

## What to check

Set execution and output budgets. Verify timeouts terminate child processes as well
as the parent renderer.
