# Sepolia V3 Router ABI Mismatch

Discovered on 2026-06-21 while validating `_find_best_fee_v3` for Sepolia testnet.

## Failing Router

**Address:** `0x3bFA4769FB09eefC5a80d6E87c3B9C650f7Ae48E`  
**Network:** Sepolia Testnet (Chain ID 11155111)  
**Function selector:** `0x04e45aaf`  
**Text signature:** `exactInputSingle((address,address,uint24,address,uint256,uint256,uint160))`

## Why Standard ABI Fails

Canonical Uniswap V3 `exactInputSingle` has **8 parameters**, but this router on Sepolia expects **7 parameters**.

Result: any call that follows the canonical 8-param layout reverts with:
- `ContractLogicError('execution reverted', '0x')`
- Decoded revert: `Too little received` or `STF` (SelfTransfer)

## Parameters (7-param variant)

```solidity
function exactInputSingle((address tokenIn, address tokenOut, uint24 fee, address recipient, uint256 deadline, uint256 amountIn, uint160 sqrtPriceLimitX96)) external payable returns (uint256 amountOut);
```

## ABI Override (JSON for web3.py)

```json
[
  {
    "inputs": [
      {
        "components": [
          {"internalType": "address", "name": "tokenIn", "type": "address"},
          {"internalType": "address", "name": "tokenOut", "type": "address"},
          {"internalType": "uint24", "name": "fee", "type": "uint24"},
          {"internalType": "address", "name": "recipient", "type": "address"},
          {"internalType": "uint256", "name": "deadline", "type": "uint256"},
          {"internalType": "uint256", "name": "amountIn", "type": "uint256"},
          {"internalType": "uint160", "name": "sqrtPriceLimitX96", "type": "uint160"}
        ],
        "internalType": "struct ISwapRouter.ExactInputSingleParams",
        "name": "params",
        "type": "tuple"
      }
    ],
    "name": "exactInputSingle",
    "outputs": [{"internalType": "uint256", "name": "amountOut", "type": "uint256"}],
    "stateMutability": "payable",
    "type": "function"
  }
]
```

## Repro Steps

```python
router_custom = w3.eth.contract(
    address=Web3.to_checksum_address(SEPOLIA_V3_ROUTER),
    abi=SEPOLIA_V3_ROUTER_ABI
)

# Fails (8-param):
# router.functions.exactInputSingle((tokenIn, tokenOut, fee, recipient, deadline, amountIn, amountOutMin, sqrtPriceLimitX96)).call({"from": sender})

# Works (7-param):
out = router_custom.functions.exactInputSingle((
    token_in, token_out, fee, recipient, deadline, amount_in, 0
)).call({"from": sender})
```

## Implications

- The bot's `_get_router_v3()` must load this ABI when the connected chain is Sepolia, or code that assumes the canonical ABI will silently fail.
- Pool existence alone is not sufficient; the router ABI must match the deployed bytecode.
- Other Sepolia routers may have similar customizations; always verify ABI by decoding a live transaction or reading etherscan source rather than assuming canonical signatures.
