# EVM/Web3 PR Review Checklist

Use this when reviewing on-chain / EVM code in PRs. These patterns recur in bot and DeFi repos.

## 1. Address Validation
- Hex addresses must be 42 chars (`0x` + 40 hex), checksum case consistent, no letters outside `0-9a-fA-F` especially embedded uppercase like `V` in the middle (`...1V7...` should be `...1v7...`).
- On-chain, `Web3.to_checksum_address` will fix case, but malformed chars still raise and TX will fail.
- Bridges/approvals: recipient/router addresses must be checksum-validated before use.

## 2. Router / DEX Detection Fallbacks
- Detection by name string (`"v3" in name`) is brittle. If a V3 router is mis-labeled, the bot will build a V2 TX and it will fail.
- Safer: detect by known V3 router addresses first, then fall back to name heuristics.

## 3. Multicall / WETH Unwrapping
- Native->token V3 multicall often leaves residual WETH in the router contract if `exactInputSingle` output > `min_out`.
- Cleanup pattern: include `refundETH()` and/or `unwrapWETH9(remaining, user)` as the last step, or set `recipient = user` and handle unwrap at user wallet.

## 4. Fee Tier Auto-Detect Performance
- Brute-forcing all 4 V3 fee tiers with `exactInputSingle` static calls per swap is expensive (4 RPC calls).
- Cache best fee per `(router, pair, amount_range)` for the session or write to local state.
- Add a timeout or fallback if auto-detect takes too long (>3-5s).

## 5. EIP-1559 Gas Estimation Pitfalls
- `baseFeePerGas` from `get_block("latest")` is NOT atomic with `eth_sendTransaction`. A busy chain can spike baseFee between read and send.
- Mitigation: use a safety buffer (e.g., +10-20%) on top of the utilization multiplier, or rely more on `maxPriorityFeePerGas` so the miner picks it up even if baseFee moves.
- Always set a minimum priority fee (>=1 gwei) and keep legacy fallback for chains without EIP-1559.

## 6. V2 vs V3 Function Detection
- V2 routers expose `WETH()`; V3 routers expose `WETH9()`. Mixed detection logic should try both, with proper exception handling per call.
- Don’t assume `WETH()` works on every router just because it worked on a V2 router in a different chain.

## 7. Approval Requirements
- For token->native and token->token V3, ensure `approve()` is checked/executed before the swap path; a silent `approval_needed` flag makes this fuzzier in reviews.
- A missing approval will cause the TX to fail after gas is spent.

## 8. Random-Address Sending UX Risk
- Generating raw random addresses and sending funds there permanently loses access if the private keys aren’t stored.
- If the bot intentionally burns/burns, require a double confirmation and explicit warning, or save the private keys to a generated wallet store.

## 9. Multi-Wallet Round-Robin & Scheduling
- Confirm scheduled tasks won’t die silently with Termux deep sleep; recommend `termux-wake-lock` or `tmux` in the docs near the scheduler setup.
- Avoid silent failures: if a scheduled TX fails silently, the user may think everything ran fine.
