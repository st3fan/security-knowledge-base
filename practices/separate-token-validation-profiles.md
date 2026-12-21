---
type: SecurityPractice
title: "Separate token validation profiles"
description: "Check token type and required claims per endpoint."
tags: [jwt, authentication]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JSON_Web_Token_Cheat_Sheet.md"
    title: "OWASP — JSON Web Token Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/REST_Assessment_Cheat_Sheet.md"
    title: "OWASP — REST Assessment Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Separate token validation profiles

## When it applies

A valid token for one purpose may be accepted in another context.

## What to check

Check token type and required claims per endpoint. Verify an identity token cannot
substitute for an access token.
