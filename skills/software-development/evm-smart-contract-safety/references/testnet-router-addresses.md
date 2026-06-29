# Testnet Router & Token Addresses

Quick reference for verified addresses used during V3 fee cache testing and V2 swap configuration.

## Monad Testnet (Chain ID: 10143 / 41455 depending on config source)

| Contract | Address |
|----------|---------|
| WMON (Wrapped MON) | `0x760AfE86E5De5fa0Ee542fc7B7B713e1c5425701` |
| ZKSwap V2 Router | `0x3be49777B2Dc6CEd93d4bfA0ad8ca1a0c2114917` |
| Bean Swap Router | `0xCa810D095e90Daae6e867c19DF3A57F440BDB0D7` |

## Sepolia Testnet (Chain ID: 11155111)

| Contract | Address |
|----------|---------|
| WETH | `0xfFf9976782d46CC05630D1f6eBAb18b2324d6B14` |
| Uniswap V3 Router (SwapRouter02) | `0x3bFA4769FB09eefC5a80d6E87c3B9C650f7Ae48E` |
| Uniswap V3 Factory | `0x0227628f3F023bb0B980b67D528571c95c6DaC1c` |
| USDC (Circle) | `0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238` |
| LINK | `0x779877A7B0D9E8603169DdbD7836e478b4624789` |
| UNI | `0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984` |

## Active V3 Pools on Sepolia (probed)

| Pair | Fee | Pool Address | Liquidity (raw) |
|------|-----|--------------|-----------------|
| WETH/USDC | 100 | `0xFeEd501c2B21D315F04946F85fC6416B640240b5` | 3,221,104,376,119,098 |
| WETH/USDC | 500 | `0x3289680dD4d6C10bb19b899729cda5eEF58AEfF1` | 15,909,383,291,411,530 |
| WETH/USDC | 3000 | `0x6Ce0896eAE6D4BD668fDe41BB784548fb8F59b50` | 8,079,359,878,085,903 |
| WETH/USDC | 10000 | `0x6418EEC70f50913ff0d756B48d32Ce7C02b47C47` | 51,264,541,486,368,297 |
| WETH/LINK | 3000 | `0xDD7CC9a0dA070fB8B60dC6680b596133fb4A7100` | 435,872,867,322,124,010,555 |
| WETH/UNI | 3000 | `0x287B0e934ed0439E2a7b1d5F0FC25eA2c24b64f7` | 193,108,940,499,635,461,092 |

## RPC Endpoint Notes

- `https://rpc.sepolia.org` — returns 404 for JSON-RPC (do not use)
- `https://ethereum-sepolia.publicnode.com` — working Sepolia RPC
