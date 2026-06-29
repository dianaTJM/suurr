# Onchain-bot Test Suite Session (2026-06-28)

## Summary
- Wallet used: `0xC11B7A03B924C24F91364986139D0BeceA20b2EF` (testnet farming wallet)
- Chains tested: 19 testnet chains from `onchain_config.json`
- Actions performed:
  1. Balance check (D)
  2. Send native to random address (A)
  3. Swap via wrap/unwrap (B)

## Key Findings
- 6 chains had non-zero balance: Monad, Sepolia, BSC Testnet, Arbitrum Sepolia, Base Sepolia, Berachain Bepolia
- All 6 chains succeeded in sending native tx (0.00001 amount)
- Swap (wrap/unwrap) succeeded on Sepolia (both directions) and Monad (wrap only); Monad unwrap failed due to WMON contract issue
- Balance deltas reflected gas costs only (no value loss)

## Files Generated
- `balance_check.json` – snapshot of balances before any tx
- `send_results.json` – details of each send tx
- `swap_results.json` – details of wrap/unwrap txs
- `test_suite_report.json` – aggregated summary

## Workflow Pattern for Future Sessions
1. **Balance Check**: Query native balance on all testnets; skip zero-balance chains for tx.
2. **Send Tx**: For each chain with balance, send minimal amount to a fresh random address.
3. **Swap Tx** (if router configured):
   - Wrap native → WETH (deposit) using router's WETH address.
   - Unwrap WETH → native (withdraw) using same WETH contract.
   - Record success/failure; note any contract ABI mismatches.
4. **Reporting**: Compare pre/post balances to verify gas costs; log tx hashes and errors.

## Notes on Specific Chains
- **Monad Testnet**: WMON contract appears non-standard or not deployed; wrap succeeded, unwrap failed.
- **Berachain Bartio**: RPC endpoint not reachable (deprecated; use Bepolia instead).
- **Sepolia**: Alchemy RPC placeholder replaced with public RPC (`https://ethereum-sepolia-rpc.publicnode.com`) for reliability.

## Recommendations
- Before running swap/bridge, ensure `tokens` and `bridge_contracts` are populated in config.
- For Monad, investigate WMON contract address and ABI; consider using a known stable token (e.g., USDC) if available.
- Regularly update RPC endpoints; consider implementing a fallback RPC list per chain.