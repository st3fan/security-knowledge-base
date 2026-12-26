---
type: SecurityPractice
title: "Authorize trusted scripts with nonces or hashes"
description: "Inspect enforced script policy."
tags: [web, csp, xss, nginx]
generated: { by: "codex/gpt-6", at: "2026-12-26T19:07:18Z" }
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Content_Security_Policy_Cheat_Sheet.md"
    title: "OWASP — Content Security Policy Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - id: nginx-guide
    resource: "https://wisdom.gitbook.io/gyan/nginx/security-hardening-in-nginx#id-10.-final-consolidated-configuration"
    title: "Security Hardening in NGINX — CSP header and HTML substitution"
  - id: csp-nonce-docs
    resource: "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP#nonces"
    title: "MDN — Content Security Policy nonces"
---

# Authorize trusted scripts with nonces or hashes

## When it applies

Broad script origins may permit unintended execution.

## What to check

Inspect enforced script policy. Use unpredictable per-response nonces for approved
dynamic scripts or hashes for fixed content.

When NGINX adds the header and substitutes a nonce into HTML, inspect the final
header and document together. Verify that the nonce in the enforced
`script-src` matches the attributes on approved scripts only. Confirm that
separate responses, including responses delivered through any intermediary
cache, use different nonces.[^nginx-guide][^csp-nonce-docs]

[^nginx-guide]: Example of setting the header and substituting into HTML at the proxy.
[^csp-nonce-docs]: Matching header and script values, per-response freshness, and caching.
