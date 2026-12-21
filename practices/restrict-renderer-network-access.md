---
type: SecurityPractice
title: "Restrict renderer network access"
description: "Deny outbound access at the network boundary and allow only required resource origins."
tags: [file-handling, ssrf]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Server_Side_Document_and_Media_Rendering_Cheat_Sheet.md"
    title: "OWASP — Server-Side Document and Media Rendering Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Restrict renderer network access

## When it applies

Document references can cause background requests to private services.

## What to check

Deny outbound access at the network boundary and allow only required resource
origins.
