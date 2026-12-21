---
type: SecurityPractice
title: "Reject untrusted native object streams"
description: "Trace serialized inputs including stored blobs to object loaders."
tags: [deserialization, java]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Deserialization_Cheat_Sheet.md"
    title: "OWASP — Deserialization Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DotNet_Security_Cheat_Sheet.md"
    title: "OWASP — DotNet Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Java_Security_Cheat_Sheet.md"
    title: "OWASP — Java Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Code_Review_Cheat_Sheet.md"
    title: "OWASP — Secure Code Review Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Reject untrusted native object streams

## When it applies

Object reconstruction can execute application behavior.

## What to check

Trace serialized inputs including stored blobs to object loaders. Prefer a data-only
format with an explicit schema.
