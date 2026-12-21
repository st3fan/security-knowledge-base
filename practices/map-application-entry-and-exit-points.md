---
type: SecurityPractice
title: "Map application entry and exit points"
description: "Compare deployed endpoints, jobs and integrations with the data flow map."
tags: [threat-modeling]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.md"
    title: "OWASP — Attack Surface Analysis Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Secure_Product_Design_Cheat_Sheet.md"
    title: "OWASP — Secure Product Design Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/Threat_Modeling_Cheat_Sheet.md"
    title: "OWASP — Threat Modeling Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Map application entry and exit points

## When it applies

Undocumented interfaces escape security review.

## What to check

Compare deployed endpoints, jobs and integrations with the data flow map. Include
administrative and indirect channels.
