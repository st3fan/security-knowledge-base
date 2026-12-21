---
type: SecurityPractice
title: "Block local file references in renderers"
description: "Check the renderer disables local file loading and unsupported resource schemes."
tags: [file-handling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md"
    title: "OWASP — Server-Side Document and Media Rendering Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Block local file references in renderers

## When it applies

Embedded resource links can expose host files in generated output.

## What to check

Check the renderer disables local file loading and unsupported resource schemes.
