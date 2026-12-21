---
type: SecurityPractice
title: "Avoid implicit token delivery"
description: "Inspect registered flows and use authorization code exchange with PKCE instead of returning access tokens in redirects."
tags: [oauth, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/OAuth2_Cheat_Sheet.md"
    title: "OWASP — OAuth 2.0 Protocol Cheatsheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Avoid implicit token delivery

## When it applies

Tokens in front-channel responses can leak through browser handling.

## What to check

Inspect registered flows and use authorization code exchange with PKCE instead of
returning access tokens in redirects.
