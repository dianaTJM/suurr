# Termux Packages Reference

Complete package list installed by the setup wizard, organized by category.

## Base System
| Package | Purpose |
|---------|---------|
| `git` | Version control |
| `curl` / `wget` | HTTP clients |
| `unzip` / `zip` / `tar` / `gzip` | Archive tools |
| `clang` / `make` / `cmake` / `pkg-config` | Build toolchain |
| `openssh` | SSH client/server |
| `termux-api` | Termux:API CLI tools |
| `jq` | JSON processor |
| `htop` | Process viewer |
| `tree` | Directory tree |
| `fzf` | Fuzzy finder |
| `ripgrep` / `fd` | Fast search |
| `vim` / `micro` / `nano` | Editors |
| `proot` / `proot-distro` | Linux containers |
| `sqlite` / `libsqlite` | SQLite database |
| `openssl-tool` / `libffi` / `libffi-dev` | Crypto/FFI |
| `readline` / `readline-dev` | Line editing |
| `zlib` / `zlib-dev` | Compression |
| `bzip2` / `bzip2-dev` | Compression |
| `libxml2` / `libxslt` | XML/XSLT |
| `postgresql` / `postgresql-dev` | PostgreSQL |
| `redis` | Redis server/client |
| `ffmpeg` | Media processing |
| `imagemagick` | Image processing |

## Languages & Runtimes
| Package | Purpose |
|---------|---------|
| `python` / `python-pip` / `python-dev` | Python 3.11+ |
| `nodejs` / `npm` | Node.js 20+ |
| `golang` | Go 1.22+ |
| `rust` / `cargo` | Rust stable |
| `lua54` / `luarocks` | Lua 5.4 |
| `perl` | Perl 5.38+ |
| `php` | PHP 8.3+ |
| `ruby` | Ruby 3.3+ |
| `default-jdk` | OpenJDK 21 |
| `docker` / `docker-compose` | Containers (rootless) |

## Python Packages (pip)

### Data Science / ML
- `numpy` — array computing
- `pandas` — dataframes
- `scipy` — scientific computing
- `scikit-learn` — ML algorithms
- `matplotlib` / `seaborn` / `plotly` — plotting
- `torch` / `torchvision` / `torchaudio` — PyTorch (CPU)
- `transformers` / `accelerate` / `peft` / `bitsandbytes` — HuggingFace
- `sentencepiece` / `tiktoken` — tokenizers
- `llama-cpp-python` — GGUF inference

### Web / API
- `requests` / `httpx` / `aiohttp` — HTTP clients
- `beautifulsoup4` / `lxml` — HTML parsing
- `fastapi` / `uvicorn` — async web framework
- `sqlalchemy` / `alembic` — ORM/migrations
- `redis-py` — Redis client
- `psycopg2-binary` — PostgreSQL driver
- `pymongo` — MongoDB driver
- `elasticsearch` — Elasticsearch client

### Dev Tools
- `jupyter` / `jupyterlab` / `ipykernel` — notebooks
- `pytest` / `pytest-asyncio` — testing
- `black` / `ruff` / `mypy` — formatting/linting/type-check
- `python-dotenv` — env files
- `rich` / `textual` — terminal UI
- `pyyaml` / `toml` — config formats
- `openpyxl` / `python-docx` — Office files
- `pillow` / `opencv-python-headless` — images

### AI / LLM
- `ollama` — Ollama client
- `llama-index` — RAG framework
- `langchain` / `langchain-community` / `langchain-core` — LLM apps
- `huggingface_hub` — HF Hub client
- `datasets` — HF datasets

## Node.js Packages (npm global)

### AI / Coding Agents
- `@anthropic-ai/claude-code` — Claude Code CLI
- `@openai/codex` — OpenAI Codex CLI
- `@google/gemini-cli` — Gemini CLI
- `@vercel/ai` — Vercel AI SDK

### MCP Servers
- `@modelcontextprotocol/sdk` — MCP SDK
- `@modelcontextprotocol/server-filesystem` — FS access
- `@modelcontextprotocol/server-github` — GitHub API
- `@modelcontextprotocol/server-sqlite` — SQLite
- `@modelcontextprotocol/server-postgres` — PostgreSQL

### Dev Tools
- `typescript` / `ts-node` — TypeScript
- `vite` / `vitest` — build/test
- `eslint` / `prettier` — lint/format
- `pm2` — process manager
- `nodemon` — auto-reload
- `concurrently` — parallel commands

## LLM Tools (Standalone)

### Ollama
Local LLM server. Install: `curl -fsSL https://ollama.com/install.sh | sh`
Models: `ollama pull llama3.2`, `ollama pull codellama`, `ollama pull nomic-embed-text`

### llama.cpp
Built from source at `~/llama.cpp`. Binaries: `llama-cli`, `llama-server`, `llama-embedding`
GGUF models from HuggingFace: `huggingface-cli download <repo> --local-dir ~/models`

## Hermes Config

Full config at `~/.hermes/config.yaml` enables all 26 toolsets:
```
terminal file web browser coding skills cronjob delegation
session_search memory vision image_gen tts x_search
youtube-content github email productivity research data-science
mlops devops smart-home social-media creative note-taking
autonomous-ai-agents dogfood yuanbao
```

## Shell Aliases (100+)

### Git
`gs` `ga` `gc` `gp` `gl` `gd` `gb` `gco` `gcb`

### Python
`py` `pip` `venv` `jlab`

### Node
`ni` `nid` `nr` `nrd` `nrb` `nt`

### Docker
`d` `dc` `dps` `di` `dex`

### Hermes
`h` `hc` `hs` `hp` `hm` `hcr` `hst` `hlg`

### Termux
`wake` `unwake` `bat` `vol` `toast` `notif` `vib` `tts` `mic` `cam` `sms` `contact` `loc` `clip` `clipset`

### Proot
`ubuntu` `debian` `arch` `alpine` `fedora`

## Utility Scripts (`~/.local/bin/`)

| Script | Purpose |
|--------|---------|
| `sysinfo` | System overview (OS, CPU, memory, storage, versions) |
| `backup-hermes` | Timestamped tarball of `~/.hermes` |
| `restore-hermes` | Restore from backup tarball |
| `update-all` | Update pkg, pip, npm, rust, ollama |
| `hermes-quick` | Placeholder for CLI prompting |

## Demo Script

`~/demo-hermes-tools.py` exercises all Hermes tools:
- `terminal`, `read_file`, `write_file`, `search_files`, `patch`
- `web_search`, `web_extract`
- `skill_view`, `skill_manage`
- `memory`, `session_search`
- `cronjob`
- `delegate_task`
- `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_scroll`, `browser_vision`, `browser_console`, `browser_get_images`, `browser_back`, `browser_press`
- `vision_analyze`, `image_generate`, `text_to_speech`

Run: `python3 ~/demo-hermes-tools.py`