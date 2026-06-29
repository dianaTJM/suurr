# Testnet Faucets 2025 - Manual Claim Links

**Status**: All public testnet faucets require captcha/login/API key as of 2025. No simple HTTP POST endpoints work programmatically.

## Sepolia (Ethereum Testnet)
1. **Google Cloud Faucet** (recommended, no mainnet balance required)
   - URL: https://cloud.google.com/application/web3/faucet/ethereum/sepolia
   - Requires: Google account
   - Amount: 0.05 ETH per 24h

2. **Alchemy Faucet**
   - URL: https://www.alchemy.com/faucets/ethereum-sepolia
   - Requires: Alchemy account (free tier)
   - Amount: 0.5 ETH per 24h
   - Note: May require 0.001 ETH on mainnet

3. **Chainlink Faucet**
   - URL: https://faucets.chain.link/sepolia
   - Requires: GitHub login
   - Amount: 0.5 ETH per 24h

4. **QuickNode Faucet**
   - URL: https://faucet.quicknode.com/ethereum/sepolia
   - Requires: QuickNode account
   - Amount: 0.05 ETH per 12h

5. **PK910 PoW Faucet** (mining required)
   - URL: https://sepolia-faucet.pk910.de/
   - Requires: Mining (proof-of-work)
   - Note: No captcha but requires computational work

## Base Sepolia (Base L2 Testnet)
1. **Coinbase Developer Platform** (recommended)
   - URL: https://www.coinbase.com/developer-platform/products/faucet
   - Requires: Coinbase account
   - Amount: 0.1 ETH per 24h
   - Also supports USDC, EURC testnet tokens

2. **Alchemy Faucet**
   - URL: https://www.alchemy.com/faucets/base-sepolia
   - Requires: Alchemy account
   - Amount: 0.5 ETH per 24h

3. **QuickNode Faucet**
   - URL: https://faucet.quicknode.com/base/sepolia
   - Requires: QuickNode account
   - Amount: 0.05 ETH per 12h

## Polygon Amoy Testnet
1. **Polygon Official Faucet**
   - URL: https://faucet.polygon.technology/
   - Requires: Polygon login
   - Amount: 0.5 POL per 24h

2. **Alchemy Faucet**
   - URL: https://www.alchemy.com/faucets/polygon-amoy
   - Requires: Alchemy account
   - Amount: 0.5 POL per 24h

## Arbitrum Sepolia Testnet
1. **Alchemy Faucet**
   - URL: https://www.alchemy.com/faucets/arbitrum-sepolia
   - Requires: Alchemy account
   - Amount: 0.5 ETH per 24h

2. **QuickNode Faucet**
   - URL: https://faucet.quicknode.com/arbitrum/sepolia
   - Requires: QuickNode account
   - Amount: 0.05 ETH per 12h

## Optimism Sepolia Testnet
1. **Alchemy Faucet**
   - URL: https://www.alchemy.com/faucets/optimism-sepolia
   - Requires: Alchemy account
   - Amount: 0.5 ETH per 24h

2. **QuickNode Faucet**
   - URL: https://faucet.quicknode.com/optimism/sepolia
   - Requires: QuickNode account
   - Amount: 0.05 ETH per 12h

## Implementation Notes

### Why No Programmatic Access?
- **Abuse prevention**: Faucets are rate-limited and require human verification
- **Cost control**: Testnet tokens have real infrastructure costs
- **Sybil resistance**: Captcha/login prevents automated mass-claiming

### Bot Strategy
When auto-faucet fails (which it will in 2025):
1. Log the failure with clear message: "Auto-faucet tidak tersedia (captcha/login required)"
2. Display manual claim links for the user
3. Return `False` gracefully (don't crash)
4. Caller should skip transaction if balance remains 0

### Future-Proofing
If a faucet provider launches a public API without captcha:
1. Add endpoint to `FAUCETS` dict in `_request_faucet()`
2. Verify response `Content-Type: application/json` (not HTML)
3. Test with wallet address before declaring success
4. Update this reference file with the working endpoint

### Alternative: BuildBear / Private Sandboxes
For unlimited testnet tokens without faucet limits:
- **BuildBear**: Private sandbox with unlimited testnet ETH
- **Hardhat/Foundry local network**: Fork mainnet or use local testnet
- **Anvil/Ganache**: Local development chains

These don't require faucets but are isolated environments, not public testnets.
