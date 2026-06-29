# Custom OpenAI-Compatible Provider Configuration

This reference documents the complete setup for adding a custom OpenAI-compatible provider (like AgentRouter, OpenRouter, or any OpenAI API-compatible endpoint) to Hermes Agent.

## Key Insight: Two-Part Configuration Required

Simply setting `model.provider: custom:xxx` and `model.base_url` is **not sufficient**. You MUST also define the provider in the `providers:` section of `config.yaml` with:
- `type: openai`
- `base_url` (the API base URL)
- `models:` list (model IDs available via this provider)

---

## Complete Setup Steps

### 1. Add Provider Definition to `config.yaml`

```yaml
providers:
  agentrouter:
    type: openai
    base_url: https://agentrouter.org/v1
    models:
      - claude-opus-4
      - claude-opus-4-7
      - claude-sonnet-4
      - gpt-4o
      - gpt-4o-mini
      - deepseek/deepseek-chat
      - deepseek/deepseek-reasoner
```

### 2. Set Model to Use This Provider

```yaml
model:
  provider: custom:agentrouter  # or just "agentrouter" if not using custom: prefix
  base_url: https://agentrouter.org/v1
  model: anthropic/claude-opus-4  # format: provider/model
```

### 3. Configure Credential Pool

```yaml
credential_pool_strategies:
  agentrouter:
    key_env: AGENTROUTER_API_KEY
```

### 4. Set API Key (one of)

**Temporary (current shell only):**
```bash
export AGENTROUTER_API_KEY="sk-xxx..."
```

**Permanent (add to ~/.bashrc):**
```bash
echo 'export AGENTROUTER_API_KEY="sk-xxx..."' >> ~/.bashrc && source ~/.bashrc
```

**Via Hermes auth (stored securely):**
```bash
hermes auth add agentrouter
# Follow prompts
```

---

## Testing the Configuration

### Validate API Key First
```bash
curl -H "Authorization: Bearer $AGENTROUTER_API_KEY" https://agentrouter.org/v1/models
```

### Test via Hermes
```bash
hermes chat -q "Test message" -m agentrouter/anthropic/claude-opus-4
```

---

## AgentRouter-Specific Issues (from June 2025 session)

### Key Format & Auth Problems

**Documentation says `sk-xxx` format**, but **all `sk-` keys tested failed with 401 "unauthorized client detected"**:

| Key tested | Prefix | Result |
|------------|--------|--------|
| `sk-hdtC...` | `sk-` | ❌ 401 `unauthorized client detected` |
| `sk-aHf...` | `sk-` | ❌ 401 `unauthorized client detected` |
| `sk-j7y...` | `sk-` | ❌ 401 `unauthorized client detected` |
| `sk-O0f...` | `sk-` | ❌ 401 `unauthorized client detected` |

**Error meaning:** `unauthorized client detected` = **account-level rejection**, not just invalid key format. Possible causes:
- Account trial expired / requires upgrade
- Billing/quota exhausted
- Email/domain verification pending
- Account not approved for API access

### Endpoint Format Confusion

Medium article (Claude Code setup) shows **Anthropic format**: `https://agentrouter.org/`
But OpenAI-compatible format for Hermes needs: `https://agentrouter.org/v1`

**If OpenAI format fails**, try Anthropic provider config instead:
```yaml
model:
  provider: anthropic
  base_url: https://agentrouter.org/
  model: claude-opus-4
credential_pool_strategies:
  anthropic:
    key_env: ANTHROPIC_API_KEY  # set to AgentRouter sk-xxx key
```

### Recommended Alternative: OpenRouter

**OpenRouter is more reliable** for accessing Claude Opus 4, Sonnet 4, and all Anthropic models:
- ✅ Single API key for 300+ models
- ✅ Transparent billing (top-up $5 minimum)
- ✅ High reliability, production-ready
- ✅ No account verification hurdles

```yaml
model:
  provider: openrouter
  model: anthropic/claude-opus-4
# Set OPENROUTER_API_KEY from https://openrouter.ai/keys
```

---

## Common Pitfalls

| Issue | Cause | Fix |
|-------|-------|-----|
| `Unknown provider 'custom:agentrouter'` | Missing provider definition in `providers:` | Add provider block with `type: openai` |
| `HTTP 401: 无效的令牌` / `unauthorized client` | Invalid/expired API key | Regenerate key at https://agentrouter.org/console/token |
| `HTTP 404` model not found | Wrong model ID format | Use `provider/model` format (e.g., `anthropic/claude-opus-4`) |
| Changes not taking effect | Config cached | Run `/reset` in chat or restart Hermes CLI/gateway |

---

## Model ID Format for AgentRouter

AgentRouter requires the `provider/model` format:
- `anthropic/claude-opus-4`
- `anthropic/claude-sonnet-4`
- `openai/gpt-4o`
- `openai/gpt-4o-mini`
- `deepseek/deepseek-chat`
- `deepseek/deepseek-reasoner`

Check available models at: https://agentrouter.org/console

---

## Quick Reference: Minimal Config Snippet

```yaml
model:
  default: nvidia/nemotron-3-ultra:free
  provider: custom:agentrouter
  base_url: https://agentrouter.org/v1
  model: anthropic/claude-opus-4

providers:
  agentrouter:
    type: openai
    base_url: https://agentrouter.org/v1
    models:
      - claude-opus-4
      - claude-sonnet-4
      - gpt-4o
      - deepseek/deepseek-chat

credential_pool_strategies:
  agentrouter:
    key_env: AGENTROUTER_API_KEY
```

---

## Related

- [Hermes Providers Documentation](https://hermes-agent.nousresearch.com/docs/integrations/providers)
- `hermes model` — interactive model/provider picker
- `hermes config edit` — open config.yaml in $EDITOR
- `hermes doctor` — diagnose config issues