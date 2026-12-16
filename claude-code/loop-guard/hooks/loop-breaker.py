#!/usr/bin/env python3
"""Claude Code PreToolUse hook: stop a model from repeating the same tool call.

It records every tool call (tool name + exact input) per session. When the
same call shows up LOOP_GUARD_MAX times within the last LOOP_GUARD_WINDOW
calls, the hook blocks it (exit code 2). Claude Code then skips the tool and
shows the model the message below, which tells it to change approach.

An edit (Edit/Write/MultiEdit/NotebookEdit) changes the files, so running the
same test or build command again after one is legitimate. For that reason an
edit clears the remembered non-edit calls. Repeated identical edits are still
counted, because a failing edit retried unchanged is the most common loop.

Needs only python3. Settings via environment variables:
  LOOP_GUARD_MAX     calls allowed before blocking (default 3, so the 3rd is blocked)
  LOOP_GUARD_WINDOW  how many recent calls to look at (default 8)
  LOOP_GUARD_OFF=1   disable the hook
"""
import hashlib
import json
import os
import re
import sys
import tempfile

EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}


def main() -> int:
    if os.environ.get("LOOP_GUARD_OFF") == "1":
        return 0
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0  # never break Claude Code because of odd input

    max_repeats = int(os.environ.get("LOOP_GUARD_MAX", "3"))
    window = int(os.environ.get("LOOP_GUARD_WINDOW", "8"))

    session = re.sub(r"[^A-Za-z0-9_-]", "_", str(data.get("session_id", "nosession")))
    tool = str(data.get("tool_name", "?"))
    tool_input = data.get("tool_input", {})
    sig = hashlib.sha1(
        json.dumps({"t": tool, "i": tool_input}, sort_keys=True).encode()
    ).hexdigest()[:16]

    state_file = os.path.join(tempfile.gettempdir(), f"claude-loop-guard-{session}.json")
    try:
        with open(state_file) as f:
            history = json.load(f)
    except Exception:
        history = []

    if tool in EDIT_TOOLS:
        # Files changed: earlier reads/commands may legitimately be repeated now.
        history = [h for h in history if h["tool"] in EDIT_TOOLS]

    history.append({"tool": tool, "sig": sig})
    history = history[-window:]

    try:
        with open(state_file, "w") as f:
            json.dump(history, f)
    except Exception:
        pass

    count = sum(1 for h in history if h["sig"] == sig)
    if count < max_repeats:
        return 0

    msg = (
        f"LOOP DETECTED: this exact {tool} call (same arguments) was already made "
        f"{count - 1} times recently. "
        "Its result will not change, so it was NOT run again. "
    )
    if tool in ("Edit", "MultiEdit"):
        msg += (
            "If the edit failed, Read the file again (with offset and limit) and copy "
            "old_string exactly from that fresh output, or use a smaller old_string. "
        )
    elif tool == "Read":
        msg += (
            "You already have this file content above in the conversation. Use it, or "
            "read a DIFFERENT part by passing another offset and limit. "
        )
    msg += (
        "Look at the earlier result, then take a different step. If you are stuck, "
        "stop and tell the user what is blocking you."
    )
    print(msg, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
