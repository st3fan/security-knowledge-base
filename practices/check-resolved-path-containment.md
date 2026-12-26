---
type: SecurityPractice
title: "Check resolved path containment"
description: "Resolve the path relative to a trusted root and compare path components."
tags: [file-handling, input-validation, symfony, nginx, configuration]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.md"
    title: "OWASP — Path Traversal Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Symfony_Cheat_Sheet.md"
    title: "OWASP — Symfony Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://blog.detectify.com/industry-insights/common-nginx-misconfigurations-that-leave-your-web-server-ope-to-attack/"
    title: "Detectify — Common Nginx misconfigurations that leave your web server open to attack"
---

# Check resolved path containment

## When it applies

Lexical prefix checks can mistake sibling directories for descendants.

## What to check

Resolve the path relative to a trusted root and compare path components. Test
absolute paths and sibling names.

For an NGINX directory `alias` ending in a slash, check that the prefix
`location` also ends in a slash. Otherwise a partial path component can match
and leave a parent-directory segment after substitution. Verify with a fixture
that a file just outside the aliased directory stays inaccessible.
