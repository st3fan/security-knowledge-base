---
type: SecurityPractice
title: "Prepare a non-model bidding fallback"
description: "Exercise the control that switches bidding to predeployed rules without waiting for retraining."
tags: [advertising, ai, incident-response]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Prepare a non-model bidding fallback

## When it applies

An unsafe model may continue making spending decisions during an incident.

## What to check

Exercise the control that switches bidding to predeployed rules without waiting for
retraining.
