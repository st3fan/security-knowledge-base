---
type: SecurityPractice
title: "Model access relationships explicitly"
description: "Where permissions depend on relationships or attributes, include them in the decision and test changes with the role held constant."
tags: [authorization]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Authorization_Cheat_Sheet.md"
    x-redirects:
      - "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Access_Control_Cheat_Sheet.md"
    title: "OWASP — Authorization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.md"
    title: "OWASP — Zero Trust Architecture Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Model access relationships explicitly

## When it applies

A role alone may not capture ownership or resource state.

## What to check

Where permissions depend on relationships or attributes, include them in the
decision and test changes with the role held constant.
