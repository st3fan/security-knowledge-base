---
type: SecurityPractice
title: "Use trusted DNS resolvers for dynamic upstreams"
description: "Verify that NGINX resolves dynamic upstream hostnames through an approved DNS resolver on a trusted network."
tags: [nginx, networking, configuration]
generated: { by: "codex/gpt-6", at: "2026-12-26T19:07:18Z" }
sources:
  - id: nginx-guide
    resource: "https://wisdom.gitbook.io/gyan/nginx/security-hardening-in-nginx#id-1.-base-configuration-and-global-security-settings"
    title: "Security Hardening in NGINX — Global settings"
  - id: nginx-resolver-docs
    resource: "https://nginx.org/en/docs/http/ngx_http_core_module.html#resolver"
    title: "NGINX documentation — DNS resolver"
---

# Use trusted DNS resolvers for dynamic upstreams

## When it applies

When NGINX resolves upstream hostnames at runtime, the resolver's answers
determine where requests go. A resolver outside the deployment's trust boundary
can send traffic to an unintended destination.[^nginx-guide][^nginx-resolver-docs]

## What to check

Identify which upstreams use runtime DNS and trace the effective `resolver`
setting through configuration includes and scope overrides. Compare the
resolver addresses with the deployment's approved DNS configuration. Verify that
NGINX reaches those resolvers over the intended trusted network. Where runtime
evidence is available, resolve a staging upstream and confirm the lookup reaches
an approved resolver.[^nginx-resolver-docs]

[^nginx-guide]: Example of a resolver configured for upstream lookups.
[^nginx-resolver-docs]: Resolver behavior and trusted network guidance.
