# Pooga Labs (poogalabs.com)

## Project Type
NFT collection waitlist /shitlist

## Registration Endpoint
```
POST https://poogalabs.com/api/shitlist
Content-Type: application/json
```

## Required Fields
```json
{
  "downBadLevel": "Rock Bottom",        // Radio: "Down Catastrophic" | "Down Horrendous" | "Rock Bottom"
  "strategy": "HOLD",                   // Radio: "HOLD" | "FLIP" | "PANIC SELL"
  "timesBoughtTop": "21-50",            // Radio: "0" | "1-5" | "6-20" | "21-50" | "I Lost Count"
  "ethWallet": "0x...",                 // EVM wallet address
  "xHandle": "@username",                // X/Twitter handle (with @)
  "biggestBag": "CRYPTO",               // Radio: "CRYPTO" | "MEMECOINS" | "NFTs"
  "hasWalletFunds": true,                // Checkbox
  "followsRockBottom": true,             // Checkbox - must follow @rockbottomnfts
  "xPostUrl": "https://x.com/.../status/..."  // REQUIRED - X post link
}
```

## Critical Note
**This form requires X/Twitter posting as part of submission.** The `xPostUrl` field is mandatory and must be a valid X post URL. Cannot be automated without manual X interaction.

## Profile for registration
- Name: jalaluddin
- Email: tajinbirt@gmail.com
- Wallet: 0x3E947a1B809847AA635c88ba1C1C95A14F518268
- X: @Jalaluddin9922

## Status
❌ Cannot complete - requires X post which user requested to skip
