---
type: SecurityPractice
title: "Bind approval to the proposed tool action"
description: "Compare the executing identity, tool, target and arguments with the approved request."
tags: [ai, advertising, agents, authorization, mcp]
sources:
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md"
    title: "OWASP — AI-Powered Advertising Systems Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/AI_Agent_Security_Cheat_Sheet.md"
    title: "OWASP — AI Agent Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md"
    title: "OWASP — LLM Prompt Injection Prevention Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
  - resource: "https://github.com/OWASP/CheatSheetSeries/blob/e87325e273ef8f1b602b3ad3faddb14d33b8c392/cheatsheets/MCP_Security_Cheat_Sheet.md"
    title: "OWASP — MCP (Model Context Protocol) Security Cheat Sheet"
    x-license: "https://creativecommons.org/licenses/by-sa/4.0/"
    x-changes: "Adapted into a security review check."
---

# Bind approval to the proposed tool action

## When it applies

An agent could change a transaction after a reviewer approved it.

## What to check

Compare the executing identity, tool, target and arguments with the approved
request. Reject altered or expired approvals.
