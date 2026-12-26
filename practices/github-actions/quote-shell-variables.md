---
type: SecurityPractice
title: "Quote shell variables used as single arguments"
description: "Preserve argument boundaries when workflow inputs contain whitespace."
tags: [github-actions, injection, input-validation]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-an-intermediate-environment-variable"
    title: "GitHub Docs — Secure use reference"
---

# Quote shell variables used as single arguments

## When it applies

Even a value safely passed through `env` can become multiple arguments during
unquoted shell expansion.

## What to check

In Bash commands that expect one argument, check for double quotes around the
expansion. Test with a value containing spaces and confirm the command receives it as
one argument.
