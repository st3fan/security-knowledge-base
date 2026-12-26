---
type: SecurityPractice
title: "Bound NGINX waits for upstream servers"
description: "Verify that reverse proxy connect, send, and read timeouts limit how long stalled upstreams hold resources."
tags: [nginx, resource-limits, networking, configuration]
generated: { by: "codex/gpt-6", at: "2026-12-26T18:49:33Z" }
sources:
  - id: nginx-hardening
    resource: "https://gixy.getpagespeed.com/nginx-hardening-guide/#8-secure-proxy-configurations"
    title: "Gixy — Complete NGINX Hardening Guide"
  - id: nginx-proxy-docs
    resource: "https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_read_timeout"
    title: "NGINX documentation — Proxy timeouts"
---

# Bound NGINX waits for upstream servers

## When it applies

A stalled upstream can leave reverse proxy connections busy while the request
is connected, written, or read.

## What to check

Review the effective `proxy_connect_timeout`, `proxy_send_timeout`, and
`proxy_read_timeout` against the behavior each route permits. Send and read
timeouts measure inactivity between operations. Verify slow or streaming
routes against their own expectations and use a controlled upstream fixture
to check that a stalled operation releases the connection.[^nginx-hardening][^nginx-proxy-docs]

[^nginx-hardening]: Reverse proxy configuration.
[^nginx-proxy-docs]: Timeout semantics.
