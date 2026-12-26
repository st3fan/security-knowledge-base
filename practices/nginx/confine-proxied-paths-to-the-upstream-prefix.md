---
type: SecurityPractice
title: "Confine proxied paths to the upstream prefix"
description: "Check that prefix replacement and upstream normalization keep requests within the intended route."
tags: [nginx, configuration, web, networking]
sources:
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Confine proxied paths to the upstream prefix

## When it applies

When `proxy_pass` includes a URI, NGINX replaces the matching `location`
prefix with that URI. A missing path boundary can let the upstream resolve a
request outside the public route.

## What to check

If the upstream directory ends in a slash, include the trailing slash in the
`location` prefix too. A `/catalog/` mapping should accept `/catalog/item` and
exclude `/catalogitem`. If both return the same content, inspect the paths a
test backend receives. It may collapse duplicate slashes. Verify that resolving
parent segments cannot escape the mapped path.
