# Onchain-bot Test Run Reference

## Context
Test all testnet chains using wallet `0xC11B7A03B924C24F91364986139D0BeceA20b2EF`.
Script: `python -c "from onchain_bot import *; ..."` loop over `cfg.get_chains()` with `type == 'testnet'`.

## Issue: Monad Testnet Duplicate Chain ID
- Local config had `monad-testnet` (chain_id 10143) AND `Monad Testnet` (chain_id 41455).
- Official Monad Testnet uses chain ID 10143.
- Fix: Remove `Monad Testnet` entry and keep `monad-testnet`.

## Issue: Invalid chain ID send error
- When sending on `monad-testnet`, RPC returned: `Invalid chain ID: expected 10143, got 41455`.
- Root cause: duplicate chain entry mismatch; resolved by cleanup above.

## Connectivity Result Summary
Connected: monad-testnet, DAC-testnet, Sepolia, Polygon Amoy, Arbitrum Sepolia, Optimism Sepolia, Avalanche Fuji, Base Sepolia, Scroll Sepolia, Linea Sepolia, zkSync Sepolia, Blast Sepolia, Gnosis Chiado, Mantle Sepolia.
Failed connect: Holesky, BSC Testnet, Berachain Bartio, Unichain Sepolia.

## Swap Coverage
- Only Sepolia and monad-testnet had configured `dex_routers`.
- No routers for other testnets, so swap tests were skipped for them.

## Minimal Fix Pattern
- Delete exact duplicate/chainId-wrong entry.
- Re-run connectivity script to confirm single valid RPC response.
- Use `web_search` or official docs for authoritative chain ID, not assumptions.
