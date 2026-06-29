---
name: termux-hermes-setup
description: Bootstrap complete Hermes Agent environment on Android Termux with all tools, packages, and integrations
category: devops
tags: [termux, android, hermes, setup, bootstrap, environment, llm, ai, development]
version: "1.0"
---

# Termux + Hermes Full Setup

Class-level skill for bootstrapping a complete Hermes Agent environment on Android Termux with all available tools, packages, and integrations.

## When to Use
- Fresh Termux install needing full Hermes + dev environment
- New Android device setup for AI-assisted development
- Rebuilding environment after factory reset / data loss
- Onboarding new team members to Hermes-on-Termux workflow

## Prerequisites
- Termux installed from F-Droid (not Play Store — outdated)
- Termux:API app installed from F-Droid (for sensors/notifications)
- Internet connection (first run downloads ~2-3 GB)
- Storage permission granted (`termux-setup-storage`)

## Quick Start
```bash
# One-liner (downloads and runs)
bash <(curl -fsSL https://raw.githubusercontent.com/<your-repo>/termux-hermes-setup.sh)

# Or local
bash ~/setup-wizard/final-setup-wizard.sh
```

## What Gets Installed

### Termux Base Packages
Core: `git curl wget unzip zip tar gzip python python-pip python-dev nodejs npm clang make cmake pkg-config openssh termux-api jq htop tree fzf ripgrep fd vim micro nano proot proot-distro sqlite libsqlite openssl-tool libffi libffi-dev readline readline-dev zlib zlib-dev bzip2 bzip-dev libxml2 libxslt postgresql postgresql-dev redis ffmpeg imagemagick golang rust cargo lua54 luarocks perl php ruby default-jdk docker docker-compose`

### Python Ecosystem (ML/Data/Web)
`numpy pandas scipy scikit-learn matplotlib seaborn plotly jupyter jupyterlab ipykernel requests httpx aiohttp beautifulsoup4 lxml pyyaml toml python-dotenv rich textual pytest pytest-asyncio black ruff mypy fastapi uvicorn sqlalchemy alembic redis-py psycopg2-binary pymongo elasticsearch openpyxl python-docx pillow opencv-python-headless torch torchvision torchaudio transformers accelerate peft bitsandbytes sentencepiece tiktoken llama-cpp-python`

### Node.js Ecosystem
`typescript ts-node @anthropic-ai/claude-code @openai/codex @google/gemini-cli @vercel/ai vite vitest eslint prettier pm2 nodemon concurrently @modelcontextprotocol/sdk @modelcontextprotocol/server-filesystem @modelcontextprotocol/server-github @modelcontextprotocol/server-sqlite @modelcontextprotocol/server-postgres`

### LLM / AI Tools
- **Ollama** — local LLM server (`curl -fsSL https://ollama.com/install.sh | sh`)
- **llama.cpp** — built from source (`~/llama.cpp`)
- **Python**: `ollama llama-index langchain langchain-community langchain-core huggingface_hub datasets`

### Hermes Configuration
Creates `~/.hermes/` structure:
```
~/.hermes/
├── config.yaml              # Main config (all toolsets enabled)
├── skills/                  # Custom skills directory
│   └── README.md
├── plugins/
├── cron/
├── memories/
├── scripts/
└── profiles/default/        # Profile-specific dirs
    ├── skills/
    ├── plugins/
    ├── cron/
    └── memories/
```

Config enables all 26 toolsets: `terminal file web browser coding skills cronjob delegation session_search memory vision image_gen tts x_search youtube-content github email productivity research data-science mlops devops smart-home social-media creative note-taking autonomous-ai-agents dogfood yuanbao`

### Shell Enhancements (`.bashrc` / `.zshrc`)
100+ aliases for: git (`gs`, `ga`, `gc`, `gp`, `gl`, `gd`, `gb`, `gco`, `gcb`), python (`py`, `pip`, `venv`, `jlab`), node (`ni`, `nid`, `nr`, `nrd`, `nrb`, `nt`), docker (`d`, `dc`, `dps`, `di`, `dex`), hermes (`h`, `hc`, `hs`, `hp`, `hm`, `hcr`, `hst`, `hlg`), termux (`wake`, `bat`, `vol`, `toast`, `notif`, `vib`, `tts`, `mic`, `cam`, `sms`, `contact`, `loc`, `clip`), proot (`ubuntu`, `debian`, `arch`, `alpine`, `fedora`)

Functions: `mkcd`, `extract`, `serve`, `json`, `urlencode`, `urldecode`

### Proot Distro
Ubuntu container with dev tools pre-installed. Access via `ubuntu` alias.

### Utility Scripts (`~/.local/bin/`)
- `sysinfo` — system overview
- `backup-hermes` — timestamped backup of `~/.hermes`
- `restore-hermes` — restore from backup tarball
- `update-all` — updates pkg, pip, npm, rust, ollama
- `hermes-quick` — placeholder for CLI prompting

### Termux:API Integration
Battery, notifications, TTS, microphone, camera, SMS, contacts, location, clipboard — all functional after installing Termux:API app.

### SSH & Git
Ed25519 key generated at `~/.ssh/id_ed25519`, git config set with user.name "Khairaa Abidah", SSH agent auto-start in `.bashrc`.

## Demo Script
`~/demo-hermes-tools.py` — exercises all Hermes tools programmatically:
- `terminal`, `file` ops (read/write/search/patch)
- `web_search`, `web_extract`
- `search_files`
- `skill_view`, `skill_manage`
- `memory`, `session_search`
- `cronjob`
- `delegate_task`
- `browser_*` (navigate, snapshot, click, type, scroll, vision, console, images)
- `vision_analyze`, `image_generate`, `text_to_speech`

Run: `python3 ~/demo-hermes-tools.py`

## Pitfalls & Gotchas

| Issue | Fix |
|-------|-----|
| `pkg install` hangs on "Configuring..." | Kill with Ctrl+C, run `dpkg --configure -a`, retry |
| Python packages fail (numpy, torch) | Use `--index-url https://download.pytorch.org/whl/cpu` for torch; skip heavy ML packages on low-RAM devices |
| Ollama install fails | Android kernel may not support; use `llama.cpp` instead |
| `proot-distro install ubuntu` slow | First run downloads ~500MB; subsequent runs use cache |
| Termux:API commands return "not found" | Install Termux:API **app** from F-Droid, not just `pkg install termux-api` |
| SSH key not added to agent | Run `eval "$(ssh-agent -s)" && ssh-add ~/.ssh/id_ed25519` manually once |
| Hermes config not picked up | Restart Hermes / reload config: `hermes config reload` |
| Storage permission denied | Run `termux-setup-storage` and allow in Android popup |

## Verification Checklist
After running, verify:
- [ ] `hermes status` shows connected
- [ ] `python3 ~/demo-hermes-tools.py` runs without errors
- [ ] `sysinfo` shows all components
- [ ] `ubuntu` drops into Ubuntu shell
- [ ] `termux-battery-status` returns JSON
- [ ] `cat ~/.ssh/id_ed25519.pub` shows public key
- [ ] `ll` / `gs` / `py` / `ni` / `h` aliases work

## Updating
Re-run the script — it's idempotent (skips already-installed packages). For Hermes config changes, edit `~/.hermes/config.yaml` directly.

## References
- `references/termux-packages.md` — complete package list with descriptions
- `references/hermes-config.yaml` — annotated config template
- `references/demo-script.py` — full demo script source
- `templates/bashrc-hermes.sh` — shell config template