# Solana DeFi & Risk Audit Agent Skill (`solana-defi-ops`)

Built for the **Superteam Earn — Solana AI Kit Skill Bounty** (`https://superteam.fun`).

## Overview
A modular, zero-dependency **Agent Skill (`SKILL.md`)** designed for AI coding and execution agents (Claude Code, Cursor, OpenAI Codex, and Solana Agent Kit). It enables autonomous agents to verify SOL balances, audit SPL token mint/freeze authorities (including `USDG` and `USDC`), and query live Jupiter V6 swap routes without running heavy local validators or installing bloated SDK dependencies.

## Structure
- `skills/solana-defi-ops/SKILL.md` — Structured agent instructions, triggers, and safety guardrails.
- `skills/solana-defi-ops/scripts/solana_skill_cli.py` — Pure Python 3 standard-library CLI (`balance`, `audit-mint`, `quote`).
- `skills/solana-defi-ops/references/MINTS.md` — Verified SPL token & program address reference.

## Quick Verification
```bash
python skills/solana-defi-ops/scripts/solana_skill_cli.py audit-mint --mint USDG
python skills/solana-defi-ops/scripts/solana_skill_cli.py quote --input-mint SOL --output-mint USDG --amount 1000000000
```
