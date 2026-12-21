---
type: SecurityPractice
title: "Prevent browser MIME sniffing"
description: "Set the correct content type and `X-Content-Type-Options: nosniff` on applicable responses."
tags: [web, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTTP_Headers_Cheat_Sheet.md"
    title: "OWASP — HTTP Security Response Headers Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prevent browser MIME sniffing

## When it applies

Content can be interpreted as a more dangerous type.

## What to check

Set the correct content type and `X-Content-Type-Options: nosniff` on applicable
responses.
