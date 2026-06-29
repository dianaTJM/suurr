---
name: "evm-testnet-orchestration"
title: "EVM Testnet Orchestration"
description: "Multi-chain EVM testnet automation: connectivity audits, RPC verification, activity runs (send/swap), router checks, and config cleanup for airdrop farming. Use when working with testnet chains, verifying RPC health, running automated testnet transactions, or maintaining chain/router configs for onchain-bot style flows."
---

# EVM Testnet Orchestration

## Context
Use this skill when the user wants to:
- Audit EVM testnet connectivity and RPC health
- Run automated testnet transactions (send, swap) from a single or multi-wallet setup
- Clean up duplicate/wrong chain configs (e.g., Monad Testnet chain ID fixes)
- Verify DEX router contracts on testnets and handle swap failures
- Produce machine-readable test reports (JSON) for later review

## Entry Checklist
1. Read the project config first (`onchain_config.json` or equivalent). Do not guess paths.
2. Validate chain IDs against official documentation before editing.
3. **Verify wallet configuration**: Ensure the wallet being used is intended for testnet (not mainnet) to avoid accidental mainnet transactions.
4. Remove duplicate chain entries with incorrect metadata (wrong chain ID, wrong explorer).
5. Do not touch mainnet assets; restrict all executions to testnet.
6. Check that `tokens` and `bridge_contracts` sections are populated if planning swap/bridge operations; empty objects will cause those functions to fail.

## RPC Provider Management

### Primary / Paid Provider Override Pattern
When the user wants to use a paid/private RPC provider (e.g., Alchemy) as the **primary** RPC for a chain:
1. Read credentials from `.env` first — do **not** hardcode keys or full endpoints in the config file.
2. Keep the config file as a fallback / placeholder (e.g., `"rpc": "ALCHEMY_ENDPOINT"` or a public fallback URL) so the bot still works when env vars are absent.
3. Apply the env override at runtime inside the config loader, not by writing secrets into JSON.
4. Support both common env shapes:
   - `ALCHEMY_ENDPOINT=https://eth-sepolia.g.alchemy.com/v2/<key>` → use as-is.
   - `ALCHEMY_API_KEY=<key>` only → construct endpoint dynamically: `https://eth-sepolia.g.alchemy.com/v2/{key}`.
5. Verify the override with a small runtime test (check `Config().get_chains()[chain_name]['rpc']`).

### RPC Verification Protocol
- For each testnet, attempt `engine.connect(name)` from the codebase's engine class.
- If connection fails:
  1. Test RPC directly with raw Web3 first to isolate the issue:
     ```python
     from web3 import Web3
     w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={'timeout':15}))
     print(w3.is_connected())
     ```
     - If direct Web3 works but `engine.connect()` fails → bug in the bot's connect method or mismatched chain_id.
     - If direct Web3 also fails → bad RPC endpoint.
  2. Search official chain docs / ChainList (chainlist.org) for current RPC endpoints.
  3. Test multiple RPC alternatives in a batch loop to find a working one faster.
  4. **Check if the testnet itself is still active** — some testnets get deprecated (e.g., Berachain bArtio → Bepolia). If all RPCs across multiple providers fail, the testnet may be sunset.
  5. Update only the failing RPC in the config (mind the JSON format — use double quotes `"` not single quotes `'`).
  6. Reconnect and record success/fail.
- Keep a result map: `connect: bool`, `balance: float|null`, `random_send: success|error|skipped`, `swap: {router: success|error}`.
- Reference files:
  - `references/monad-testnet.md` — Monad testnet parameters and known config issues.
  - `references/berachain-bepolia.md` — Berachain Bepolia (replaces deprecated bArtio).

## Transaction Test Pattern (Python)
- Load `Config()` and `BlockchainEngine(config)`.
- Use the first configured wallet unless user specifies otherwise.
- For each connected testnet:
  - Record balance in native token.
  - Generate a fresh random destination address (`Account.create().address`).
  - Send a tiny amount (e.g., 0.002 native) if balance ≥ threshold.
  - For each configured router on that chain:
    - Try `swap_native_to_token(wallet, router_address, weth_address, tiny_amount)`.
    - Record success or error string.
- Write final results to `test_results.json`.

## Config Hygiene
- Normalize chain names to lowercase keys where possible, but preserve display names if used by the UI.
- Remove entries that are exact duplicates with wrong metadata (prefer the correct official entry).
- Do not delete mainnet chains; only edit/delete testnet entries when explicitly fixing errors.

## Reporting Format
For each chain tested, report:
- Name, chain ID, symbol, RPC used
- Connection result
- Balance
- Random send: success tx hash or error
- Swap results per router: success tx hash or error

## Auto-Faucet Reality (2025)
**All public testnet faucets now require captcha/login/API key.** No more simple HTTP POST.

When implementing auto-faucet:
1. **Try API endpoints first** — check `Content-Type: application/json` in response (HTTP 200 with HTML = captcha/login page, not success)
2. **Graceful fallback** — if all APIs fail, log manual claim links for user
3. **Don't crash** — return False, let caller handle (skip transaction if balance 0)
4. **Rate limit** — 60s between attempts per address/chain

Manual claim links per chain: see `references/testnet-faucets-2025.md`

**Pitfall**: QuickNode/Alchemy return HTTP 200 with HTML page (not JSON). Always verify `Content-Type` header before declaring success.

## Class Structure Bug Pattern
When methods appear orphaned (callable but not part of class):
- Check for separator comments (`# ═══`) at column 0 between class methods
- These break the class scope, making subsequent methods module-level
- Fix: remove the separator or ensure proper indentation (4 spaces for class methods)

## Testnet Bridging (L1 → L2)
For airdrop farming, chains often start at zero balance. Bridge native ETH from
Sepolia (or other funded L1s) to target L2s so swap/send activity can run there.

### Feasibility model
- **Deterministic bridges** (OP Stack portal, L1StandardBridge, rollup inbox): bridge
  from script and poll L2 balances.
- **UI-only/third-party bridges** (faucets, some DEX bridge UIs): not reliable to
  automate directly from Termux. If a chain has no L1 deposit contract and no
  faucet API, it is blocked until it does.
- **Blast bridge note**: L1 transaction can succeed yet never appear on L2 when the
  target contract does not execute the deposit call. If that happens twice, pause
  and treat the chain as blocked.

### OP Stack Chains (Optimism / Base / Unichain / Blast Sepolia)
- **Simplest bridge**: send native ETH directly to the `OptimismPortalProxy` contract
  on L1 (Sepolia). The portal auto-deposits to the same address on L2. No ABI call
  encoding needed — one plain value transfer.
- Verified portal addresses + full execution pattern: see `references/op-stack-portal-bridge.md`.
- Settle time: 1-3 minutes. Poll the L2 RPC `eth_getBalance`.

### Blast Sepolia Specifics
- Blast Sepolia uses its own **L1StandardBridge** on Sepolia, not the generic OP
  Stack `OptimismPortalProxy`.
- Verified bridge address: `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`.
- A plain `eth_sendRawTransaction` with only `value` sent to this contract failed
  because the contract path for deposit requires a full gateway call (~700k gas
  estimate). The L1 receipt can show success yet leave the user balance unchanged.
- Treat Blast Sepolia as **currently blocked for automated bridging** until a
  working deposit path is found.
- Full details + verification commands: see `references/blast-sepolia-bridge.md`.

### Scroll / Linea Sepolia (Gateways not yet verified)
- Scroll Sepolia and Linea Sepolia do not currently have verified L1 deposit
  contracts in this workflow. The L1 document address surfaced during the session
  was a non-contract account / wrong chain.
- If a funded source axis already exists, prefer linking from it. Otherwise do not
  burn Sepolia gas hunting for a bridge contract.
- If user wants these chains prioritized, resume via an explicit step: first build
  an RPC-verified gateway or router contract, then bridge.

### Wrapped-Native Address Verification (Critical Pitfall)
- WMON / WETH / WBNB addresses from blog posts or stale configs are frequently wrong
  or point to addresses with no deployed code.
- **Before any wrap/unwrap**: call `eth_getCode(addr)` on the target chain. Empty
  result = no contract = transaction will revert.
- Cross-reference the chain's **official token-list repo** for the canonical
  wrapped-native address. Monad's is at `github.com/monad-crypto/token-list`.
- See `references/monad-testnet.md` for the verified WMON address.

## Common Transaction Build Errors

### "Transaction must include these fields: {'nonce'}"
- When using `web3.eth.account.sign_transaction()` with a manually-built dict, the
  `nonce` field is **required** (not auto-filled). Always include:
  `'nonce': w3.eth.get_transaction_count(ADDR)`.
- `build_transaction()` auto-fills nonce, but plain dict construction does not.

### "intrinsic gas too low" (Arbitrum Sepolia)
- Arbitrum Sepolia has a higher minimum intrinsic gas cost than other L2s. A bare
  21000 for a simple ETH transfer **will revert**.
- Fix: bump `gas` to ~210000 and/or run `eth_estimateGas` then multiply by 1.2.
  Even for plain sends, estimate first on Arbitrum-class chains.

### Plain transfer to bridge contract fails unexpectedly
- Many bridge contracts (e.g. Blast L1StandardBridge) reject `data=0x` because
  `depositETH()` requires an encoded `_to` + `_gasLimit` payload. A plain value
  transfer with just `21800` gas will revert with no clear error.
- Always estimate gas for the bridge call first; if estimate returns ~500k+, the
  contract expects a full deposit call, not a simple transfer.

## User Preferences
- Respond in Indonesian unless the user switches language.
- Show concise progress updates while long-running tests execute.
- Avoid asking for confirmation unless the action touches mainnet or irreversible state.
- **Execution contract**: when asked to continue, execute fully and silently; do not
  pause for mid-flight reports unless a blocker requires user input. Reports/verification
  happen at natural completion boundaries, not between steps.
- "Mode operator" / "lakukan semaksimal mungkin tanpa bertanya" = run end-to-end
  autonomously, only stop when the user explicitly says "stop" or asks for a report.
