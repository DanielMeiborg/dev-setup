#!/usr/bin/env python3
"""Install the loop guard into ~/.claude (safe to run more than once).

1. Copies hooks/loop-breaker.py to ~/.claude/hooks/
2. Adds the PreToolUse hook to ~/.claude/settings.json (writes a backup first)
3. Appends the tool rules to ~/.claude/CLAUDE.md (or replaces an older copy)

Pass --uninstall to remove all three.
"""
import json
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLAUDE = Path.home() / ".claude"
HOOK_DST = CLAUDE / "hooks" / "loop-breaker.py"
SETTINGS = CLAUDE / "settings.json"
CLAUDE_MD = CLAUDE / "CLAUDE.md"
COMMAND = "python3 ~/.claude/hooks/loop-breaker.py"
START, END = "<!-- loop-guard rules: start -->", "<!-- loop-guard rules: end -->"


def load_settings():
    if not SETTINGS.exists():
        return {}
    text = SETTINGS.read_text()
    backup = SETTINGS.with_name(f"settings.json.bak-{time.strftime('%Y%m%d-%H%M%S')}")
    backup.write_text(text)
    print(f"  backup: {backup}")
    return json.loads(text) if text.strip() else {}


def strip_hook(settings):
    groups = settings.get("hooks", {}).get("PreToolUse", [])
    for g in groups:
        g["hooks"] = [h for h in g.get("hooks", []) if "loop-breaker.py" not in h.get("command", "")]
    groups[:] = [g for g in groups if g.get("hooks")]
    return groups


def strip_rules(text):
    if START in text and END in text:
        a, b = text.index(START), text.index(END) + len(END)
        text = text[:a].rstrip("\n") + "\n" + text[b:].lstrip("\n")
    return text


def install():
    HOOK_DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "hooks" / "loop-breaker.py", HOOK_DST)
    HOOK_DST.chmod(0o755)
    print(f"hook copied to {HOOK_DST}")

    settings = load_settings()
    groups = settings.setdefault("hooks", {}).setdefault("PreToolUse", [])
    strip_hook(settings)
    groups.append({"matcher": "*", "hooks": [{"type": "command", "command": COMMAND}]})
    SETTINGS.write_text(json.dumps(settings, indent=2) + "\n")
    print(f"hook registered in {SETTINGS}")

    rules = (HERE / "CLAUDE-rules.md").read_text().strip() + "\n"
    text = strip_rules(CLAUDE_MD.read_text()) if CLAUDE_MD.exists() else ""
    text = (text.rstrip("\n") + "\n\n" if text.strip() else "") + rules
    CLAUDE_MD.write_text(text)
    print(f"rules added to {CLAUDE_MD}")
    print("Done. Restart Claude Code (or run /hooks to check) for the hook to take effect.")


def uninstall():
    if HOOK_DST.exists():
        HOOK_DST.unlink()
        print(f"removed {HOOK_DST}")
    if SETTINGS.exists():
        settings = load_settings()
        if not strip_hook(settings) and "PreToolUse" in settings.get("hooks", {}):
            del settings["hooks"]["PreToolUse"]
        if settings.get("hooks") == {}:
            del settings["hooks"]
        SETTINGS.write_text(json.dumps(settings, indent=2) + "\n")
        print(f"hook removed from {SETTINGS}")
    if CLAUDE_MD.exists():
        CLAUDE_MD.write_text(strip_rules(CLAUDE_MD.read_text()))
        print(f"rules removed from {CLAUDE_MD}")


if __name__ == "__main__":
    uninstall() if "--uninstall" in sys.argv else install()
