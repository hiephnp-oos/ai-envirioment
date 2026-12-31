---
name: front-end-design
description: "Manual-only entry point for UI and visual design work. Use when the user explicitly starts with skill front-end-design: or asks for it by name."
---

# Front-end design

Pick one module for the request, read its `SKILL.md` and resolve its paths from that module's folder. Say which one you picked. Add a second only if the first does not cover the request.

| Module | Pick when | Needs |
| --- | --- | --- |
| [anthropic](anthropic/SKILL.md) | Default: a new page or UI that needs an aesthetic direction | Nothing |
| [impeccable](impeccable/SKILL.md) | Critique, audit, polish or harden an existing interface | Downloads an engine binary on first run |
| [hallmark](hallmark/SKILL.md) | A landing or marketing page that must not look AI-generated | Node for its scripts |
| [ui-ux-pro-max](ui-ux-pro-max/SKILL.md) | Look up styles, palettes, font pairs, chart or UX rules | Python 3 |

If the user names a module, use that one. The rules for [on-demand skills](../../AGENTS.md) still apply: no hooks, installs or external calls without approval.
