# Uniswap V3 SwapRouter Reference

## Canonical SwapRouter
- Contract: `SwapRouter.sol`
- Package: `@uniswap/v3-periphery`
- ABI includes:
  - `exactInputSingle`
  - `exactInput`
  - `multicall(uint256 deadline, bytes[] data)` and `multicall(bytes[] data)`
  - `unwrapWETH9(uint256 amountMinimum, address recipient)`
  - `refundETH()`
  - `WETH9()`

## Key Behavior
- `exactInputSingle` with `recipient = router` leaves output in the router contract.
- `refundETH()` refunds **all residual ETH/WETH** held by the router to `msg.sender`.
- It is a non-reverting no-op when the router balance is zero.
- In `multicall(deadline, data[])`, each branch runs in order on the same transaction.

## Known Fork Example
- Ethereum mainnet: `0xE592427A0AEce92De3Edee1F18E0157C05861564` is canonical.

## Custom Router Safety
- A custom router that omits `refundETH()` will revert when that branch is called.
- Best practice: only append `refundETH()` after confirming the router deployment
  matches a canonical or trusted Uniswap V3 fork.
