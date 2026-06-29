# Android/Termux 9router Integration Guide

This document details the specific workflow for using custom providers like `9router-anthropic` on Android Termux with Hermes Agent.

## Critical Android/Termux Constraint

**Direct browser authentication DOES NOT WORK** for custom providers like `9router-anthropic` on Android Termux.

### Why It Fails
- Web browsers on Termux cannot handle OpenModel/Custom Provider OAuth flows
- Browser-based authentication requires native desktop browser capabilities
- Custom provider configurations (including vision model overrides) cannot be saved via browser

### Correct Approach: Hermes CLI

```bash
# Configure 9router-anthropic provider via CLI
hermes config set providers.9router-anthropic.type openai
hermes config set providers.9router-anthropic.base_url "http://localhost:20128/v1"
hermes config set providers.9router-anthropic.api_key "your-9router-key"

# Set vision model override (critical for image routing)
hermes config set "providers.9router-anthropic.models.mimoanth/mimo-v2.5.supports_vision" true

# Set default model for this provider
hermes config set providers.9router-anthropic.default_model "mimoanth/mimo-v2.5"

# Save changes (opens default editor)
hermes config edit
```

## Vision Model Routing on Android

### What Happens Without Proper Config
1. Hermes attempts to load `9router-anthropic` provider
2. `image_routing.py` checks `supports_vision` override
3. Without explicit config, fallback to auxiliary vision processing
4. Increased costs and slower image handling

### What Happens With CLI Config
1. Hermes loads provider from `~/.hermes/config.yaml`
2. `image_routing.py` detects `custom:9router-anthropic` + `mimoanth/mimo-v2.5`
3. Routes images natively to the provider's vision endpoint
4. Faster processing, lower costs, full vision model capability

## Verification Commands

After configuration, verify the setup:

```bash
# Test provider loading (should show 9router-anthropic)
hermes config show providers.9router-anthropic.base_url

# Test vision routing
hermes doctor

# Check if provider appears in session
hermes -s model.provider 9router-anthropic
```

## Troubleshooting

### Provider Not Showing
```bash
# Re-run config edit to ensure it's saved
hermes config edit

# Restart session with new config
hermes --yolo -q "reload skills"
```

### Vision Routing Still Falling Back
```bash
# Double-check the exact config path in file
hermes config show "providers.9router-anthropic.models.mimoanth/mimo-v2.5.supports_vision"

# Verify provider name matches (should be "9router-anthropic")
hermes config show model.provider
```

## Session Persistence

### Config Not Surviving Restart
```bash
# Save config to .env for persistence
eval "$(hermes config env-path)"
hermes config set providers.9router-anthropic.api_key "your-key"

# Or use a profile for persistence
hermes profile create android-production --clone
hermes profile use android-production
```

### Manual Verification (Session Bookmark)
```bash
# Add to ~/.bash_profile for future sessions
source "$(hermes config env-path)"

# Verify on next session
hermes -s skills delegation.max_concurrent_children 1
```

## Integration with Existing Workflows

### 9router Port Configuration
If 9router runs on a different port (not default 20128):

```bash
hermes config set providers.9router-anthropic.base_url "http://localhost:PORT/v1"
```

### Authentication Methods
- **Direct API Key**: Best for automation and Termux
- **OAuth/SSO**: Not recommended for Termux due to browser limitations
- **Shared Credentials**: Use credential pools if multiple users need access

## Best Practices

1. **Always use Hermes CLI** for Android Termux configurations
2. **Save configs to `.env`** for session persistence
3. **Use profiles** for different environments (development, production)
4. **Verify vision overrides** are correctly set for image-heavy workflows
5. **Test after config changes** with `hermes doctor`

## Gotchas

### Common Mistakes

1. **Assuming browser auth works**: Causes provider loading failures
2. **Missing trailing slashes**: Config key mismatches
3. **Incorrect model path format**: `provider.name.model.name` vs nested format
4. **Forgetting to save config**: `hermes config edit` is required for changes to take effect

### Prevention

```bash
# Preventive command structure
hermes config set providers.<provider-name>.type openai
hermes config set providers.<provider-name>.base_url "<url>"
hermes config set providers.<provider-name>.api_key "<key>"
hermes config edit
```

## References

- [Hermes Agent Documentation](https://hermes-agent.nousresearch.com/docs/)
- [Android/Termux Setup](https://github.com/NousResearch/hermes-agent/wiki/Android-Setup)
- [Custom Provider Configuration](https://github.com/NousResearch/hermes-agent/wiki/Custom-Providers)

## Quick Fix Checklist

- [ ] Using Hermes CLI (not browser) for config
- [ ] Saving config via `hermes config edit`
- [ ] Verifying with `hermes doctor`
- [ ] Checking model path format
- [ ] Testing vision routing if applicable