---
type: SecurityPractice
title: "Limit workflow credentials to the operations they need"
description: "Compare each stored credential’s grants with the steps that use it."
tags: [github-actions, secrets, authorization]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Limit workflow credentials to the operations they need

## When it applies

A repository writer can change how workflows use stored credentials. Excess grants
extend that access to other systems.

## What to check

For each credential, list the resources and operations the workflow needs. Compare
them with the issuing service’s actual grants. Flag write access where every consumer
only reads.
