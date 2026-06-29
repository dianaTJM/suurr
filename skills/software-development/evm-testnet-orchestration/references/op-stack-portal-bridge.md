# OP Stack L2 Bridge via L1 Portal (Sepolia → L2 Sepolia)

## Technique: Direct-Deposit to OptimismPortalProxy
OP Stack chains (Optimism, Base, Unichain, Blast) share a canonical L1→L2 deposit
mechanism. Instead of calling `L1StandardBridge.depositETH()`, you can send native ETH
**directly** to the `OptimismPortalProxy` contract on L1 (Sepolia). The portal auto-
deposits the same amount to the sender's address on L2 with the same address.

This is the simplest possible bridge: one `eth_sendRawTransaction` with `value`, no
contract call encoding needed.

## Verified Portal Addresses (Sepolia L1)
- Optimism Sepolia OptimismPortalProxy: `0x16Fc5058F25648194471939df75CF27A2fdC48BC`
- Base Sepolia OptimismPortalProxy:     `0x49f53e41452c74589e85ca1677426ba426459e85`
- Unichain Sepolia OptimismPortalProxy:`0x0d83dab629f0e0F9d36c0Cbc89B69a489f0751bD`
- Blast Sepolia L1StandardBridge:       `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`  (Blast uses L1StandardBridge, not OptimismPortalProxy)

## ⚠️ Blast Sepolia Special Case
Blast Sepolia's canonical L1 bridge is the **L1StandardBridge** at
`0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`, not the OptimismPortalProxy. Sending
ETH to generic portal addresses may succeed on L1 but fail to credit L2 in a timely
manner. The bridge contract also requires much more gas than a plain EOA transfer.
See `references/blast-sepolia-bridge.md` for the full pattern.

## Execution Pattern
```python
# Minimal bridge: just send ETH to the portal address
tx = {
    'from': ADDR,
    'to': PORTAL_ADDRESS,   # OptimismPortalProxy
    'value': Web3.to_wei(amount_eth, 'ether'),
    'gas': 100000,
    'gasPrice': w1.eth.gas_price,
    'nonce': w1.eth.get_transaction_count(ADDR),
    'chainId': w1.eth.chain_id,  # 11155111 (Sepolia)
}
signed = w1.eth.account.sign_transaction(tx, PK)
tx_hash = w1.eth.send_raw_transaction(signed.raw_transaction)
```

## Settle Time
- 1-3 minutes for the L2 credit to appear. Poll `eth_getBalance` on the L2 RPC.

## Skip These (Custom Flows)
- **zkSync Sepolia**: requires gateway / custom bridge contract, cannot use OP Stack portal.
- **Mantle Sepolia**: uses a separate gateway, different interface.

## Pitfall: Don't skip the gas estimate
- Some OP Stack portals need more than 21000 gas. Always run `eth_estimateGas` and
  multiply by 1.2. A bare 21000 can revert silently.
