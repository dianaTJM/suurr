# Alchemy Sepolia Override (onchain-bot)

Reference implementation for making Alchemy the primary RPC provider for Sepolia in the onchain-bot codebase.

## Env vars expected

```bash
ALCHEMY_API_KEY=your_alchemy_key
# optional, takes precedence over the constructed URL:
ALCHEMY_ENDPOINT=https://eth-sepolia.g.alchemy.com/v2/your_alchemy_key
```

## Config change

In `onchain_config.json`:

```json
"Sepolia": {
  "rpc": "ALCHEMY_ENDPOINT",
  "chain_id": 11155111,
  "symbol": "ETH",
  "explorer": "https://sepolia.etherscan.io",
  "type": "testnet"
}
```

The literal string `ALCHEMY_ENDPOINT` is just a placeholder; the real endpoint is injected at runtime.

## Runtime override code

Add to the `Config` loader in `onchain_bot.py`:

```python
    def load(self):
        # ... existing load logic ...
        self._auto_populate_chains()
        self._apply_alchemy_override()

    def _apply_alchemy_override(self):
        """Use ALCHEMY_ENDPOINT or ALCHEMY_API_KEY from env for Sepolia RPC."""
        alchemy_endpoint = os.environ.get("ALCHEMY_ENDPOINT", "")
        if alchemy_endpoint and "Sepolia" in self.data.get("chains", {}):
            self.data["chains"]["Sepolia"]["rpc"] = alchemy_endpoint
        elif os.environ.get("ALCHEMY_API_KEY"):
            key = os.environ.get("ALCHEMY_API_KEY")
            self.data["chains"]["Sepolia"]["rpc"] = f"https://eth-sepolia.g.alchemy.com/v2/{key}"
```

## Verification

```python
from onchain_bot import Config
c = Config()
print(c.get_chains()["Sepolia"]["rpc"])
# https://eth-sepolia.g.alchemy.com/v2/...
```

## Why not write the endpoint into the JSON?

- Keeps API keys out of the git-tracked config.
- Allows the same codebase to use different providers across environments.
- `.env` files are already ignored by `.gitignore` in most setups.
