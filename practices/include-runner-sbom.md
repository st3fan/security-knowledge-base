---
type: SecurityPractice
title: "Include the runner image inventory in build records"
description: "Preserve the hosted image SBOM alongside the artifact’s build inventory."
tags: [github-actions, infrastructure, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#reviewing-the-supply-chain-for-github-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Include the runner image inventory in build records

## When it applies

A recipient investigating a build may otherwise have no record of the tools that
produced it.

## What to check

Check that release automation associates the matching GitHub-maintained image SBOM
with the artifact’s bill of materials. Distinguish build environment components from
packages shipped in the product.
