---
type: SecurityPractice
title: "Keep build secrets out of image layers"
description: "Use temporary build secret mounts and inspect resulting layers for retained credentials."
tags: [docker, infrastructure, secrets, nodejs]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Docker_Security_Cheat_Sheet.md"
    title: "OWASP — Docker Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Keep build secrets out of image layers

## When it applies

Build arguments or copied files can persist in image history.

## What to check

Use temporary build secret mounts and inspect resulting layers for retained
credentials.
