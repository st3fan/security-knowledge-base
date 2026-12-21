---
type: SecurityPractice
title: "Forward termination signals to the application"
description: "Stop the container and verify the application receives termination through its entry point."
tags: [nodejs, docker]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/NodeJS_Docker_Cheat_Sheet.md"
    title: "OWASP — Node.js Docker Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Forward termination signals to the application

## When it applies

Container wrappers can swallow shutdown signals.

## What to check

Stop the container and verify the application receives termination through its entry
point.
