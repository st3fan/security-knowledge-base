---
type: SecurityPractice
title: "Show device authorization intent clearly"
description: "Check the verification screen identifies the device flow and displays the code for comparison before confirmation."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Show device authorization intent clearly

## When it applies

A user may approve the wrong device during a cross-device sign-in.

## What to check

Check the verification screen identifies the device flow and displays the code for
comparison before confirmation.
