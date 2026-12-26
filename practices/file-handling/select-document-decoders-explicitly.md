---
type: SecurityPractice
title: "Select document decoders explicitly"
description: "Restrict accepted formats and configure the expected decoder before processing."
tags: [file-handling, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md"
    title: "OWASP — Server-Side Document and Media Rendering Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Select document decoders explicitly

## When it applies

Format autodetection may invoke an unexpected parser.

## What to check

Restrict accepted formats and configure the expected decoder before processing.
