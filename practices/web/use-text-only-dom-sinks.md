---
type: SecurityPractice
title: "Use text-only DOM sinks"
description: "Check plain text updates use `textContent` or equivalent text nodes rather than HTML parsing."
tags: [web, xss, output-encoding, javascript]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md"
    title: "OWASP — Cross Site Scripting Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md"
    title: "OWASP — DOM based XSS Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/HTML5_Security_Cheat_Sheet.md"
    title: "OWASP — HTML5 Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/JavaScript_and_TypeScript_Security_Cheat_Sheet.md"
    title: "OWASP — JavaScript and TypeScript Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md"
    title: "OWASP — Web Frontend Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Use text-only DOM sinks

## When it applies

HTML parsing gives markup meaning to untrusted strings.

## What to check

Check plain text updates use `textContent` or equivalent text nodes rather than HTML
parsing.
