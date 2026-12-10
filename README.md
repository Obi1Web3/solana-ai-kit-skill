<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=2800&pause=700&color=39FF14&center=true&vCenter=true&width=700&lines=root%40obi1web3%3A~%24+cd+solana-ai-kit-skill;Loading+AI+agent+skills;Compiling+Solana+workflows;Ready+to+ship." alt="Solana AI Kit Skill" />

[![Repo Card](https://github-readme-stats.vercel.app/api/pin/?username=obi1web3&repo=solana-ai-kit-skill&theme=chartreuse-dark&hide_border=true)](https://github.com/obi1web3/solana-ai-kit-skill)

</div>

```console
obiwan@obi1web3:~$ git clone [https://github.com/obi1web3/solana-ai-kit-skill.git](https://github.com/obi1web3/solana-ai-kit-skill.git)
Cloning into 'solana-ai-kit-skill'...
remote: Enumerating objects: done.
Receiving objects: 100% (128/128), done.

obiwan@obi1web3:~$ cd solana-ai-kit-skill
obiwan@obi1web3:~/solana-ai-kit-skill$ ./run.sh
[ OK ] Environment ready
[ OK ] Agent skill loaded
[ OK ] Awaiting input
```

## Overview

Describe what the project does and why it exists.

## Installation

Step-by-step setup instructions.

## Usage

How to run and use the project.

## License

MIT License.

## Installation

Detailed setup instructions go here.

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
