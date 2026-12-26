---
type: SecurityPractice
title: "Review the software inventory of the hosted runner"
description: "Check preinstalled build tools against the SBOM for the actual runner image."
tags: [github-actions, infrastructure, dependencies, supply-chain]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#reviewing-the-supply-chain-for-github-hosted-runners"
    title: "GitHub Docs — Secure use reference"
---

# Review the software inventory of the hosted runner

## When it applies

A build can use software absent from the project’s dependency manifests. The
installed versions depend on the image used for that run.

## What to check

Match the image release in the build log to its software bill of materials in the
`actions/runner-images` release assets. Use that inventory to check the tools
involved in the build for known vulnerabilities.
