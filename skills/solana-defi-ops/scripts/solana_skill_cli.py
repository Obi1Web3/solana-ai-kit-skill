#!/usr/bin/env python3
"""Lightweight Solana JSON-RPC & Jupiter Quote CLI for AI Agent Skills (Zero External Deps)."""
import argparse
import json
import sys
import urllib.request
import urllib.error

DEFAULT_RPC = "https://solana-rpc.publicnode.com"
DEVNET_RPC = "https://api.devnet.solana.com"
JUPITER_QUOTE_API = "https://lite-api.jup.ag/swap/v1"

WELL_KNOWN_MINTS = {
    "SOL": "So11111111111111111111111111111111111111112",
    "USDC": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
    "USDT": "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB",
    "USDG": "2u1tszSeqZ3qBWF3uNGPFc8TzMk2tdiwknnRMWGWjGWH",
}


def rpc_call(rpc_url: str, method: str, params: list) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    req = urllib.request.Request(rpc_url, data=payload, headers={"Content-Type": "application/json", "User-Agent": "SolanaAgentSkill/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        if "error" in data:
            raise RuntimeError(f"RPC Error: {data['error']}")
        return data["result"]


def cmd_balance(args):
    res = rpc_call(args.rpc, "getBalance", [args.address])
    lamports = res["value"]
    out = {
        "address": args.address,
        "lamports": lamports,
        "sol": round(lamports / 1_000_000_000, 9),
        "slot": res["context"]["slot"],
    }
    print(json.dumps(out, indent=2))


def cmd_audit_mint(args):
    mint = WELL_KNOWN_MINTS.get(args.mint.upper(), args.mint)
    res = rpc_call(args.rpc, "getAccountInfo", [mint, {"encoding": "jsonParsed"}])
    if not res or not res.get("value"):
        print(json.dumps({"error": "Mint account not found", "mint": mint}, indent=2))
        sys.exit(1)

    info = res["value"]["data"]["parsed"]["info"]
    mint_auth = info.get("mintAuthority")
    freeze_auth = info.get("freezeAuthority")
    risk_flags = []
    if mint_auth:
        risk_flags.append("ACTIVE_MINT_AUTHORITY")
    if freeze_auth:
        risk_flags.append("ACTIVE_FREEZE_AUTHORITY")

    out = {
        "mint": mint,
        "decimals": info.get("decimals"),
        "supply": info.get("supply"),
        "mintAuthority": mint_auth,
        "freezeAuthority": freeze_auth,
        "riskLevel": "LOW" if not risk_flags else "ELEVATED",
        "riskFlags": risk_flags,
    }
    print(json.dumps(out, indent=2))


def cmd_quote(args):
    in_mint = WELL_KNOWN_MINTS.get(args.input_mint.upper(), args.input_mint)
    out_mint = WELL_KNOWN_MINTS.get(args.output_mint.upper(), args.output_mint)
    url = f"{JUPITER_QUOTE_API}?inputMint={in_mint}&outputMint={out_mint}&amount={args.amount}&slippageBps={args.slippage}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "SolanaAgentSkill/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        summary = {
            "inputMint": in_mint,
            "outputMint": out_mint,
            "inAmount": data.get("inAmount"),
            "outAmount": data.get("outAmount"),
            "priceImpactPct": data.get("priceImpactPct"),
            "routeSteps": len(data.get("routePlan", [])),
        }
        print(json.dumps(summary, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Solana AI Kit Skill CLI")
    parser.add_argument("--rpc", default=DEFAULT_RPC, help="Solana JSON-RPC endpoint")
    sub = parser.add_subparsers(dest="command", required=True)

    p_bal = sub.add_parser("balance", help="Query SOL balance")
    p_bal.add_argument("--address", required=True)
    p_bal.set_defaults(func=cmd_balance)

    p_aud = sub.add_parser("audit-mint", help="Audit SPL token mint & freeze authorities")
    p_aud.add_argument("--mint", required=True, help="Mint pubkey or symbol (SOL, USDC, USDT, USDG)")
    p_aud.set_defaults(func=cmd_audit_mint)

    p_quo = sub.add_parser("quote", help="Fetch live Jupiter swap quote")
    p_quo.add_argument("--input-mint", required=True)
    p_quo.add_argument("--output-mint", required=True)
    p_quo.add_argument("--amount", required=True, help="Amount in base units (e.g. 1000000000 = 1 SOL)")
    p_quo.add_argument("--slippage", default="50", help="Slippage in bps (default 50)")
    p_quo.set_defaults(func=cmd_quote)

    args = parser.parse_args()
    try:
        args.func(args)
    except Exception as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
