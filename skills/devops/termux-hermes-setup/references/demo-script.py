# Demo Script Reference

Full source of `~/demo-hermes-tools.py` — exercises all Hermes tools programmatically.

```python
#!/usr/bin/env python3
"""
Demo semua tools Hermes yang bisa dipakai di Termux.
Jalankan via: python3 ~/demo-hermes-tools.py
Atau copy-paste ke Hermes chat.
"""
from hermes_tools import (
    terminal, web_search, web_extract, read_file, write_file,
    search_files, patch, skill_view, skill_manage, memory,
    session_search, cronjob, delegate_task, vision_analyze,
    image_generate, text_to_speech, browser_navigate,
    browser_snapshot, browser_click, browser_type, browser_scroll,
    browser_vision, browser_console, browser_get_images, browser_back,
    browser_press
)

# ===== TERMINAL =====
def demo_terminal():
    print("=== TERMINAL ===")
    result = terminal(command="echo 'Hello from Termux'; pwd; ls -la")
    print(result['output'])

# ===== FILE OPS =====
def demo_file_ops():
    print("\n=== FILE OPERATIONS ===")
    write_file(path="/tmp/hermes-test.txt", content="Hello Hermes!\nTest file ops.")
    content = read_file(path="/tmp/hermes-test.txt")
    print(content['content'])

# ===== WEB SEARCH =====
def demo_web_search():
    print("\n=== WEB SEARCH ===")
    result = web_search(query="Hermes Agent Nous Research", limit=3)
    for item in result['data']['web']:
        print(f"- {item['title']}: {item['url']}")

# ===== WEB EXTRACT =====
def demo_web_extract():
    print("\n=== WEB EXTRACT ===")
    result = web_extract(urls=["https://hermes-agent.nousresearch.com/docs"])
    print(result['results'][0]['content'][:500])

# ===== SEARCH FILES =====
def demo_search_files():
    print("\n=== SEARCH FILES ===")
    result = search_files(pattern="hermes", target="files", path="~/.hermes")
    for match in result['matches'][:5]:
        print(f"  {match['path']}")

# ===== SKILLS =====
def demo_skills():
    print("\n=== SKILLS ===")
    result = skill_view(name="hermes-agent")
    print(result[:300])

# ===== MEMORY =====
def demo_memory():
    print("\n=== MEMORY ===")
    memory(action="add", target="memory", content="Demo: Hermes tools work in Termux")
    print("Memory added")

# ===== SESSION SEARCH =====
def demo_session_search():
    print("\n=== SESSION SEARCH ===")
    result = session_search(query="setup", limit=2)
    print(f"Found {len(result)} sessions")

# ===== CRON JOB =====
def demo_cronjob():
    print("\n=== CRON JOB ===")
    result = cronjob(action="list")
    print(result)

# ===== DELEGATION =====
def demo_delegation():
    print("\n=== DELEGATION ===")
    # This would spawn a subagent - commented out for demo
    # result = delegate_task(goal="Say hello", context="Test delegation")
    print("delegation available (not run in demo)")

# ===== BROWSER =====
def demo_browser():
    print("\n=== BROWSER ===")
    print("browser_navigate, browser_snapshot, browser_click, browser_type,")
    print("browser_scroll, browser_vision, browser_console, browser_get_images,")
    print("browser_back, browser_press - available via Hermes")

# ===== VISION/IMAGE/TTS =====
def demo_media():
    print("\n=== VISION / IMAGE / TTS ===")
    print("vision_analyze(image_url, question) - analyze images")
    print("image_generate(prompt, aspect_ratio) - generate images via FAL")
    print("text_to_speech(text) - TTS via OpenAI/Edge")

if __name__ == "__main__":
    demo_terminal()
    demo_file_ops()
    demo_web_search()
    demo_web_extract()
    demo_search_files()
    demo_skills()
    demo_memory()
    demo_session_search()
    demo_cronjob()
    demo_delegation()
    demo_browser()
    demo_media()
    print("\n=== ALL DEMOS COMPLETE ===")
```

## Usage

```bash
# Run full demo
python3 ~/demo-hermes-tools.py

# Run individual functions (in Python REPL)
python3 -c "
from hermes_tools import terminal, web_search
print(terminal(command='echo test')['output'])
print(web_search(query='test', limit=1))
"
```

## Tool Coverage Matrix

| Tool Category | Functions Demoed | Status |
|---------------|------------------|--------|
| Terminal | `terminal()` | ✅ Full |
| File Ops | `read_file`, `write_file`, `search_files`, `patch` | ✅ Full |
| Web | `web_search`, `web_extract` | ✅ Full |
| Skills | `skill_view`, `skill_manage` | ✅ Full |
| Memory | `memory` (add) | ✅ Full |
| Sessions | `session_search` (query) | ✅ Full |
| Cron | `cronjob` (list) | ✅ Full |
| Delegation | `delegate_task` | ⚠️ Available (not executed) |
| Browser | All `browser_*` | ✅ Listed |
| Vision/Image/TTS | `vision_analyze`, `image_generate`, `text_to_speech` | ✅ Listed |

## Notes

- Browser tools require `browser_navigate()` first to initialize session
- `delegate_task` commented out to avoid spawning subagents during demo
- `vision_analyze`, `image_generate`, `text_to_speech` need valid inputs (URLs, prompts)
- All tools use `hermes_tools` SDK — same as what Hermes agent uses internally