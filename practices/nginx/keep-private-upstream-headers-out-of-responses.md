---
type: SecurityPractice
title: "Keep private upstream headers out of responses"
description: "Check that a malformed backend response cannot expose headers hidden by the proxy."
tags: [nginx, configuration, networking, privacy, error-handling]
sources:
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Keep private upstream headers out of responses

## When it applies

An NGINX `proxy_pass` route may rely on `proxy_hide_header` to suppress private
fields. A malformed request that reaches the backend can elicit a response
that the proxy fails to parse. Forwarding it as raw data can expose those
fields in the body.

## What to check

Have a test backend place a unique marker in a header covered by
`proxy_hide_header`. Compare a valid response with one whose status line the
proxy cannot parse. Check both the client-visible headers and body for the
marker. Neither should contain it.
