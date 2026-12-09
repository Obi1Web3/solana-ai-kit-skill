---
name: solana-defi-ops
description: Autonomous Solana DeFi, SPL Token, Jupiter Quote, and Wallet Risk Audit skill for AI coding and execution agents. Uses lightweight JSON-RPC and REST endpoints with zero local validator overhead.
---

# Solana DeFi & On-Chain Operations Skill

## Purpose
Equips AI agents (Claude Code, Cursor, Codex, and Solana Agent Kit workflows) to inspect Solana wallets, verify SPL token mint authorities, fetch real-time Jupiter V6 swap routes, and simulate transaction safety before execution.

## When to Use This Skill
- User asks to check SOL or SPL token balances for a Solana address.
- User requests a swap quote, slippage estimate, or liquidity route between Solana tokens (SOL, USDC, USDG, JUP, BONK).
- User asks to audit a token mint for freeze/mint authority risks before interacting.

## Execution Tool (`scripts/solana_skill_cli.py`)
Run the zero-dependency Python 3 CLI directly against Solana Mainnet/Devnet RPC:

```bash
# 1. Check SOL balance (lamports & SOL)
python skills/solana-defi-ops/scripts/solana_skill_cli.py balance --address <PUBKEY>

# 2. Audit SPL Token Mint (supply, decimals, mint/freeze authority safety)
python skills/solana-defi-ops/scripts/solana_skill_cli.py audit-mint --mint <TOKEN_MINT>

# 3. Fetch live Jupiter swap quote (e.g., 1 SOL -> USDC)
python skills/solana-defi-ops/scripts/solana_skill_cli.py quote --input-mint So11111111111111111111111111111111111111112 --output-mint EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v --amount 1000000000
```

## Safety Guardrails
1. **Read-Only Default:** Never request or log raw base58 private keys in prompts or stdout.
2. **Authority Check:** Always run `audit-mint` before recommending any swap into an unverified SPL token; warn immediately if `freezeAuthority` is non-null.
3. **Slippage Bound:** Default to `50` bps (`0.5%`) max slippage on Jupiter quotes unless explicitly overridden.
