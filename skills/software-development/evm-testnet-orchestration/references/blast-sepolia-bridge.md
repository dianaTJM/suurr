# Blast Sepolia Testnet Bridge

## Summary
Blast Sepolia is an OP Stack chain but **does not use the generic OptimismPortalProxy**
for the canonical L1→L2 ETH bridge on Sepolia. To deposit Sepolia ETH, send native
ETH directly to the Blast L1 Standard Bridge address. The sequencer credits the same
address on Blast Sepolia after a short delay.

## Verified Blast Sepolia L1 Bridge Address
- Address: `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`
- Type: L1StandardBridge (deposit contract on Sepolia)
- Destination L2: Blast Sepolia (chainId `168587773`)

## Execution Pattern
```python
from web3 import Web3
from eth_account import Account

ADDR = "0xC11B7A03B924C24F91364986139D0BeceA20b2EF"
PK = "..."  # load from config / env
bridge = "0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8"

w3 = Web3(Web3.HTTPProvider("https://ethereum-sepolia-rpc.publicnode.com"))
amount = Web3.to_wei(0.001, "ether")

tx = {
    "from": ADDR,
    "to": bridge,
    "value": amount,
    "gas": 700000,  # contract needs ~330k gas; 700k is safe
    "gasPrice": int(w3.eth.gas_price * 1.2),
    "nonce": w3.eth.get_transaction_count(ADDR),
    "chainId": 11155111,
}
signed = Account.from_key(PK).sign_transaction(tx)
tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
```

## Critical Observations (2026-06-28 session)

1. **L1 receipt success does not guarantee L2 credit for Blast Sepolia.**
   - Session produced two successfully mined L1 deposits to `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`
     (gas used ~330k, logs present). Both are confirmed on Sepolia.
   - L2 balance on `https://sepolia.blast.io` remained `0.000000` after both deposits
     and after multiple polling attempts.
   - Same tooling worked fine for Arbitrum Sepolia deposit.

2. **Treat Blast Sepolia as blocked until confirmed working.**
   - Do not burn more Sepolia gas on further Blast deposit attempts.
   - Document each attempt in `step_c_results.json` or a run log with tx hash,
     block, gas used, and poll result.

## Critical Pitfalls

1. **Do not use the wrong bridge address.**
   - Older guides mention `0x0eC143D865D90050C65f50b8B97B3c4C2F6A4B69` or similar portal
     addresses. Those transfers succeed on L1 but may not credit Blast Sepolia in a
     reasonable time (or at all).
   - Use the canonical L1StandardBridge `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8`
     for testnet deposits.

2. **Gas limit must be much larger than a plain transfer.**
   - A plain transfer to an EOA costs 21k gas.
   - The Blast bridge contract needs **~330,000 gas** for a deposit.
   - If `gas` is too low, the transaction reverts with no useful error message.
   - Recommended: set `gas = 700000` or call `eth_estimate_gas` and multiply by 1.2.

3. **Verify the deposit on L1 before waiting for L2.**
   - Successful L1 deposit should emit 4 logs from the bridge contract.
   - Check the receipt before polling Blast balance.

4. **L2 credit is not guaranteed in testnet configurations.**
   - Allow several minutes for the Blast sequencer to process the deposit.
   - Poll `eth_getBalance` on `https://sepolia.blast.io` (chainId `168587773`).
   - If balance stays zero after multiple successful polls, the Blast testnet
     sequencer may be skipping the deposit. Escalate rather than repeat.

## Verification Commands
```bash
# Sepolia L1 receipt
python3 -c "from web3 import Web3; w=Web3(Web3.HTTPProvider('https://ethereum-sepolia-rpc.publicnode.com')); r=w.eth.get_transaction_receipt('0xTXHASH'); print('status:', r.status, 'gasUsed:', r.gasUsed, 'logs:', len(r.logs))"

# Blast L2 balance
python3 -c "from web3 import Web3; w=Web3(Web3.HTTPProvider('https://sepolia.blast.io')); print(w.from_wei(w.eth.get_balance('0xC11B7A03B924C24F91364986139D0BeceA20b2EF'), 'ether'))"
```

## References
- Blast testnet bridge docs (search snippet): `0xc644cc19d2A9388b71dd1dEde07cFFC73237Dca8` listed as the canonical Sepolia deposit address.
