---
type: SecurityPractice
title: "Isolate each document conversion"
description: "Run each conversion in a disposable unprivileged sandbox with minimal read-only access."
tags: [file-handling, infrastructure]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md"
    title: "OWASP — Server-Side Document and Media Rendering Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Isolate each document conversion

## When it applies

A compromised parser may access other jobs or application credentials.

## What to check

Run each conversion in a disposable unprivileged sandbox with minimal read-only
access.
