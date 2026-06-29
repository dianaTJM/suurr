---
name: evm-smart-contract-safety
description: >
  EVM smart contract interaction safety: verifying externally-called contract compatibility,
  minimizing value leaks in DEX/router flows, and safely extending existing multicall
  and swap patterns without breaking backward compatibility.
  Use when editing swap/router smart contract integrations, adding multicall branches,
  or changing how value is transferred to/from external contracts.
  Covered areas: Uniswap V3 SwapRouter/ multicall behavior, refund mechanics,
  EIP-1559 gas safety constraints, and router detection pitfalls.
---

# EVM Smart Contract Safety

## Principles

1. Verify external contract behavior before relying on it.
2. Preserve value paths: if output goes to a contract instead of the user,
   ensure the contract can release it back completely.
3. Keep config and API contracts unchanged unless explicitly requested.
4. Modify the minimum number of files; keep fixes isolated.

---

## Uniswap V3 SwapRouter Contracts

See:
- `references/uniswap-v3-swaprouter.md`
- `references/testnet-router-addresses.md` — verified testnet addresses for Sepolia and Monad
- `references/sepolia-v3-router-abi.md` — critical ABI mismatch for Sepolia V3 router `0x3bFA...`

### Key Rule
Any flow in which `exactInputSingle` uses `recipient == router` ensures the output is **held by the router contract**.
The user never receives it by default; it is not auto-forwarded.

### Minimal Cleanup Pattern
Add `refundETH()` after unwrap/forward operations:

```python
cleanup_data = router.functions.refundETH()._encode_transaction_data()
tx = multicall([forward_or_swap_data, ..., cleanup_data], deadline)
```

Why:
- Prevents residual WETH/ETH from being trapped inside the router.
- `refundETH()` is a standard no-op when the router balance is zero.

### Compatibility Check Process
1. Confirm canonical `SwapRouter.sol` exposes `refundETH()`.
2. For a specific router address, verify source is a canonical or trusted fork.
3. For custom/unknown implementations, treat `refundETH()` as optional and
   only call it if the address matches a known good deployment.
4. Do not call `refundETH()` on V2-style routers; the function does not exist.

---

## Multicall Robustness

- Batch dependent actions in order: swap, unwrap, refund.
- Prefer SwapRouter02 signature `multicall(uint256 deadline, bytes[] data)`.
- Fall back to original `multicall(bytes[] data)` if needed.
- Failure of one branch in multicall does not revert previous branches unless
  the function is non-reentrant or requires atomic success.

---

## EIP-1559 Gas Constraints

- `maxFeePerGas = priority + baseFee * multiplier`
- Add a safety margin, e.g. 1.2x, to avoid underbidding during spikes.
- Clamp `maxPriorityFeePerGas` to at least `1 gwei` to prevent stalling.
- Fallback to legacy gas when `baseFee` is unavailable.

---

## Router Detection Fix Pattern

Previous anti-pattern: infer router version from router name string.

Preferred pattern:
1. Read `type` field from config first.
2. If missing, compare router address against known canonical router addresses.
3. Only fall back to name-based heuristics if the other two fail.

Untrusted side effect of name-based detection:
- Renamed routers or custom deployments misclassified.
- Auto-routed through wrong ABI path causing reverts.

---

## Backward Compatibility Rules

- Do not alter `Config` schema or add required fields without migration.
- Do not change public method signatures used by menu/scheduler flows.
- Isolate the fix to the minimum possible file/method scope.
- Add inline comments explaining the safety change.

## Sepolia V3 Router ABI Quirk

Sepolia testnet's widely-used Uniswap V3 router (`0x3bFA4769FB09eefC5a80d6E87c3B9C650f7Ae48E`) does **not** implement the canonical 8-param `exactInputSingle`.

**Symptom**  
Standard ABI call reverts with `Too little received` or `STF` (SelfTransfer), even when pool liquidity exists.

**Root cause**  
The deployed router uses a **7-param** ABI variant with selector `0x04e45aaf`:

```
exactInputSingle((address,address,uint24,address,uint256,uint256,uint160))
```

Where parameters are: `tokenIn, tokenOut, fee, recipient, deadline, amountIn, sqrtPriceLimitX96`

**Required action**  
For Sepolia V3 swaps, define a **chain-specific ABI override** for the router instead of using the canonical `ISwapRouter` ABI. Detect the chain/network and load the correct ABI before calling `exactInputSingle`.

**Verification**  
Confirmed via block probe: a live Sepolia transaction to this router decoded correctly only when parsed with 7 params. All 8-param `eth_call` probes reverted.

**Related**  
See `references/sepolia-v3-router-abi.md` for the exact ABI JSON and a minimal reproducer script.

---

## Android / Termux Interactive Testing Constraints

When testing Python CLI bots on Android/Termux via Hermes:
- Scripts using `input()` or `stdin` reading **cannot** be executed non-interactively via `terminal()` unless `pty=true` is set.
- Non-PTY execution will raise `EOFError: EOF when reading a line`.
- For automated verification, prefer writing a non-interactive runner script that imports the engine and calls methods directly, bypassing the CLI menu loop.
- Do not attempt to run full interactive swap flows via `terminal()` as background or foreground jobs without PTY; use a dedicated runner with `--no-input` style flags or direct method invocation.

## Monad Testnet Router Availability

In `KNOWN_DEX_ROUTERS` and project configs, Monad Testnet currently only registers **V2-compatible routers** (e.g., `zkswap-v2`, `bean-swap`).  
Consequences:
- V3-specific functions (`swap_native_to_token_v3`, `_find_best_fee_v3`) **will not apply** to Monad Testnet unless a V3 router address is added to `KNOWN_DEX_ROUTERS`.
- For Monad Testnet swaps, use the V2 flow or verify that a V3 router (e.g., Uniswap V3 `SwapRouter02`) is deployed and registered before calling V3 paths.
- Wrapped native token for Monad Testnet (`WMON`) address: `0x760AfE86E5De5fa0Ee542fc7B7B713e1c5425701`

For a full list of verified testnet router and token addresses, see `references/testnet-router-addresses.md`.

## Audit Before Patching Multicall Flows

When a user reports an issue like "WETH residue remains in router" for `swap_token_to_native_v3()`:

1. **Audit first.** Inspect the current `multicall` component list.
2. If `refundETH()` is already present in `cleanup_data`, treat the issue as **already satisfied**.
3. Do not add another `refundETH()` call or modify `_build_and_send()` / `value` tx path unless the audit actually finds it missing.
4. State the verified status before applying any patch.

This avoids blind rework and preserves minimal-change discipline.

--- 

## V3 Fee Auto-Detect Cache Pattern

When adding an in-memory cache for V3 fee tier auto-detection, follow these rules:

### Cache Key Structure
Use direction-aware keys to preserve pair-specific behavior:
- Key: `(chain_id, token_in, token_out)`
- Do NOT normalize/sort pair addresses. Reverse pairs (`ETH→USDC` vs `USDC→ETH`) are unrelated.

### What to Cache
Cache only the `best_fee` integer. Do NOT cache `best_out`, because output depends on `amount_in` and changes per transaction.

### Expiration
- TTL: 3600 seconds (1 hour).
- Store timestamp alongside `best_fee`.

### Cache Hit Flow
1. Check key and TTL.
2. If valid: perform exactly **one** `exactInputSingle` quote RPC call with the cached fee and the **current** `amount_in`.
3. If that quote succeeds with `out > 0`: return `(cached_fee, fresh_out)`.
4. If the quote fails or returns 0: treat as a miss and fall back to full scan.

### Cache Miss Flow
1. Run the full 4-tier fee scan as usual.
2. Store `(best_fee, timestamp)` in cache (not `best_out`).
3. Return `(best_fee, best_out)` from the scan.

### Logging
- Log `[CACHE HIT] fee=... key=...` on cache hits.
- Log `[CACHE MISS] fee=... key=...` on cache misses.

### Dependencies
- In-memory dict only (class-level or instance-level).
- No database, no external cache, no new pip dependencies.

### Backward Compatibility
- Do not change `_find_best_fee_v3()` signature or public behavior.
- Do not change config format.
- Do not add new required fields.
