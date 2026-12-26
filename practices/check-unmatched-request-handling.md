---
type: SecurityPractice
title: "Check how NGINX handles unmatched requests"
description: "Verify that requests outside the configured routes cannot read unintended files from the server root."
tags: [nginx, configuration, web, file-handling]
sources:
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Check how NGINX handles unmatched requests

## When it applies

A `server` block may proxy only specific paths. If no `location` matches a
request, NGINX can still serve a local file under the server's `root`.

## What to check

Trace a path outside all intended routes. Check `location /` or the effective
fallback when that block is absent. On a proxy-only server, verify that an
unmatched path cannot retrieve a test file placed under the inherited root.
Where static fallback is intentional, verify it serves only public content.
