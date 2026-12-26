---
type: SecurityPractice
title: "Check proxied paths with repeated slashes"
description: "Verify that preserving repeated slashes cannot change which local file a backend includes."
tags: [nginx, configuration, file-handling, input-validation]
sources:
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Check proxied paths with repeated slashes

## When it applies

When a backend uses request paths to select local files, preserving consecutive
slashes can expose an existing file inclusion flaw.

## What to check

Check whether the proxy overrides the default `merge_slashes on`. With
`merge_slashes off`, trace the path received by the application. Test single
and repeated separators and verify that neither form can select a file
outside the permitted set.
