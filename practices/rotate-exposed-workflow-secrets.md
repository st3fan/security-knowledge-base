---
type: SecurityPractice
title: "Rotate credentials exposed in workflow logs"
description: "Invalidate the leaked credential even if the log has been deleted."
tags: [github-actions, secrets, authentication]
sources:
  - resource: "https://docs.github.com/en/actions/reference/security/secure-use#use-secrets-for-sensitive-information"
    title: "GitHub Docs — Secure use reference"
---

# Rotate credentials exposed in workflow logs

## When it applies

Someone may have copied the value before the exposure was discovered.

## What to check

Check the issuer’s rotation record and confirm that the exposed value is no longer
valid. Verify the workflow uses the replacement. Also check [log
removal](delete-exposed-run-logs.md).
