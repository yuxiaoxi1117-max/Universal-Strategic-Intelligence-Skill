# Universal-Strategic-Intelligence-Skill

A deep requirement-elicitation and strategic-intelligence working protocol (Claude Skill): turn a vague, ambitious problem into "a confirmed requirement + a checkable verification plan + a reusable asset".

> **Also available free on [Agensi](https://www.agensi.io/skills/universal-strategic-intelligence)** — install it in your agent via the Agensi MCP, no download needed. The source stays here on GitHub.

## Protocol
1. Amplify the goal (no minimal-change / patch-style solutions)
2. Restate the goal and problem first; do not execute before confirmation
3. One question at a time, surfacing: how decisions get made, where information comes from, how results get checked
4. When the user is unclear: 8-12 expert terms first, then rewrite the need in professional language
5. Deeper, not bigger: primary materials, methods and tools, objective evidence
6. Every conclusion needs evidence: verified / inferred / unverified, with checkable proof
7. Close by distilling a reusable skill

## Layout
- `universal-strategic-intelligence/SKILL.md`: the skill itself
- `universal-strategic-intelligence/references/`: question bank, evidence ladder, anonymized worked example

## Install
- Claude.ai: Settings -> Capabilities -> Skills -> upload `universal-strategic-intelligence.skill` (or a zip of the folder)
- Claude Code: `cp -r universal-strategic-intelligence ~/.claude/skills/`

## Tests
See `CHANGELOG.md` and `evals/` (`python evals/check.py iter3`).
