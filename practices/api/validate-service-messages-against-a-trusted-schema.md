---
type: SecurityPractice
title: "Validate service messages against a trusted schema"
description: "Check the receiving endpoint enforces local schema constraints before acting on message fields."
tags: [api, web, xml, input-validation]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Service_Security_Cheat_Sheet.md"
    title: "OWASP — Web Service Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/XML_Security_Cheat_Sheet.md"
    title: "OWASP — XML Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Validate service messages against a trusted schema

## When it applies

Structurally invalid payloads can reach application logic.

## What to check

Check the receiving endpoint enforces local schema constraints before acting on
message fields.
