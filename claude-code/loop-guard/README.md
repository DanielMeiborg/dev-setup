# loop-guard

Stops a weak self-hosted model (here Qwen3.5) from repeating the same tool call in Claude Code.
Everything works on the client side; nothing needs to change on the model server.

## What's in here
| File | Purpose |
|---|---|
| `hooks/loop-breaker.py` | PreToolUse hook. Blocks the 3rd identical tool call within the last 8 calls and tells the model to change approach. |
| `CLAUDE-rules.md` | Tool rules for `~/.claude/CLAUDE.md`. The rule to always give Read an offset and limit works around Qwen3.5's known bug of looping on optional parameters. |
| `settings-snippet.json` | The hook entry for `~/.claude/settings.json`, if you'd rather add it by hand. |
| `install.py` | Installs all of the above into `~/.claude`. Safe to run again; backs up settings.json first. `--uninstall` removes it. |

Needs only `python3`.

## Install
```bash
python3 install.py
```
Then restart Claude Code. `claude-code/install.sh` overwrites `settings.json`, so run that one first.

## Behaviour
- The same tool with the same arguments for the 3rd time within the last 8 calls is **blocked**. The model sees an explanation instead of the result.
- Repeating a test or build command between edits is allowed, because an Edit or Write clears the remembered reads and commands.
- Repeating an identical failing Edit is still caught.
- Settings via environment variables: `LOOP_GUARD_MAX` (default 3), `LOOP_GUARD_WINDOW` (default 8), `LOOP_GUARD_OFF=1` to turn it off.
- State is kept per session in the system temp folder (`claude-loop-guard-<session>.json`).

## When it still loops
Press Esc, then tell it the missing piece in one line. Use `/clear` between tasks and `/compact` in long sessions, since loops mostly start at long context.
