# Monad Testnet Reference

## Verified Parameters (official)
- Network Name: Monad Testnet
- Chain ID: 10143
- Native Currency: MON
- Block Explorer: https://testnet.monadexplorer.com
- RPC (official): https://testnet-rpc.monad.xyz

## Common RPC Alternatives
- https://rpc.ankr.com/monad_testnet
- https://rpc-testnet.monadinfra.com
- https://monad-testnet-rpc.huginn.tech
- https://monad-testnet.drpc.org
- https://monad-testnet.api.onfinality.io/public
- https://monad-testnet.gateway.tatum.io

## Known Config Issue
- Legacy entry `"Monad Testnet"` with chain_id 41455 is invalid and must be removed.
- Correct key: `"monad-testnet"` with chain_id 10143.

## DEX Routers (testnet)
- ZKSwap V2: 0x3be49777B2Dc6CEd93d4bfA0ad8ca1a0c2114917
- Wrapped MON (WMON): 0xFb8bf4c1CC7a94c73D209a149eA2AbEa852BC541
- BeanSwap: 0xCa810D095e90Daae6e867c19DF3A57F440BDB0D7

## WMON Address Correction (2026-06-28)
- **WRONG**: `0x760AfE86E5De5fa0Ee542fc7B7B713e1c5425701` — no contract code at this address (verified via `eth_getCode` returns empty). Causes unwrap/deposit transactions to revert or silently fail.
- **CORRECT**: `0xFb8bf4c1CC7a94c73D209a149eA2AbEa852BC541` — pulled from official `monad-crypto/token-list` repo (`tokenlist-testnet.json`).
- Source: https://github.com/monad-crypto/token-list (tokenlist-testnet.json)
- **Pitfall**: Never trust WMON/wrapped-native addresses from blog posts or older configs. Always verify with `eth_getCode` and cross-reference the official token list before executing wrap/unwrap.
