<!-- loop-guard rules: start -->
## Tool rules (follow strictly)
- When using Read, ALWAYS pass both offset and limit (for example offset 1, limit 400). Never leave them out.
- To see more of a file, Read again with a NEW offset. Never re-read a part you already have.
- Never repeat a tool call with identical arguments. If a call gave you a result, use that result. If it failed, change something before trying again.
- If an Edit fails, Read the relevant lines again and copy old_string exactly from that fresh output. Keep old_string short (a few lines).
- Before each tool call, check: did I already do exactly this? If yes, do something else.
- After two failed attempts at the same step, stop and tell the user what is blocking you.
<!-- loop-guard rules: end -->
