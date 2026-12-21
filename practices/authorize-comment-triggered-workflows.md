---
type: SecurityPractice
title: "Authorize comment-triggered workflows"
description: "Check the actor’s permission before accepting a command from `issue_comment` or starting privileged work."
tags: [github-actions, cicd, authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/GitHub_Actions_Security_Cheat_Sheet.md"
    title: "OWASP — GitHub Actions Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Authorize comment-triggered workflows

## When it applies

People outside a project can submit issue comments.

## What to check

Check the actor’s permission before accepting a command from `issue_comment` or
starting privileged work.
