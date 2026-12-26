---
type: SecurityPractice
title: "Reject line breaks in response header values"
description: "Use header APIs that reject carriage returns and line feeds."
tags: [input-validation, web, injection, nginx, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Input_Validation_Cheat_Sheet.md"
    title: "OWASP — Input Validation Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Reject line breaks in response header values

## When it applies

Carriage returns and line feeds (CRLF) in a value can introduce another
response header.

## What to check

Use header APIs that reject carriage returns and line feeds. Test values after
decoding.

Review NGINX redirects that build `Location` from `$uri` or `$document_uri`.
Both variables contain a decoded path. When preserving the original request
URI, use `$request_uri` to retain its encoding. Verify that encoded line breaks
cannot create a second header.
