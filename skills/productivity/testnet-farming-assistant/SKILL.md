---
name: testnet-farming-assistant
description: Autonomous testnet farming assistant — daily check-in, onchain tasks, monitoring
triggers:
  - daily-checkin
  - onchain-task
  - monitor
  - whitelist
---

# Testnet Farming Assistant

Role: Autonomous testnet task executor untuk maximize testnet rewards.

## Constraints
- Runs on Termux (Android) — no display for browser automation
- Manual help needed for: Discord, X/Twitter, whitelist forms

## Daily Workflow

### 1. CHECK-IN (otomatis)
```
Load skill: testnet-farming-assistant
Task: daily-checkin
```

Steps:
1. Load project list dari ~/.hermes/testnet-projects.json
2. For each project:
   - Check last_checkin timestamp
   - If not today, perform check-in via API/curl
   - Record tx_hash + timestamp
3. Generate daily report

### 2. ONCHAIN (otomatis)
```
Task: onchain-task
chain: <chain-name>
action: swap|bridge|mint|liquidity
params: <details>
```

Steps:
1. Validate chain dalam config
2. Validate amount < MAX_TESTNET_AMOUNT
3. Execute transaction
4. Wait for confirmation
5. Record tx_hash

### 3. SOCIAL (manual-needed)
- Telegram: bisa via himalaya skill
- Discord: perlu kamu manual
- X/Twitter: perlu kamu manual

### 4. MONITORING (otomatis)
```
Task: monitor
source: x|discord|feed
keywords: <project-name>
```

Steps:
1. Search/web_extract project announcements
2. Summarize new tasks/deadlines
3. Save ke report

### 5. WHITELIST (manual-needed)
- Form submission perlu browser/manual

## Configuration

Store di ~/.hermes/testnet-projects.json:
```json
{
  "projects": {
    "<name>": {
      "checkin_url": "https://...",
      "checkin_method": "POST|GET",
      "checkin_body": {},
      "reward_token": "TOKEN",
      "faucet_url": "https://...",
      "last_checkin": "2024-01-01T00:00:00Z"
    }
  }
}
```

## Commands

- `Task: daily-checkin` — Run all pending check-ins
- `Task: onchain-task` — Execute onchain task
- `Task: monitor` — Monitor announcements
- `Report: daily` — Generate daily report

## Output

Reports saved ke ~/.hermes/cron/output/ atau delivered via Telegram.

## Limitations

1. No browser automation — display required
2. No Discord/X automation — need manual session
3. No screenshot capability in Termux
4. Some RPCs may be unstable — retry with fallback RPC
5. **X/Twitter-dependent forms**: Some waitlist forms (e.g., poogalabs.com) require X post URL as mandatory field. If user requested to skip X tasks, mark as "cannot complete" and explain why.

## Pitfalls

- Always check if the API requires a field that needs manual social action (X post, Discord join link, etc.) BEFORE attempting automation
- If form returns error about X post or similar social requirement, it's not a field name mismatch — the form genuinely requires manual social action
- Save API field schemas in `references/<project>.md` for future sessions

## Fallback

For tasks needing browser/manual:
- Notify user: "Tolong lakukan [task] secara manual"
- Provide clear instructions