# Claude Limit Guard: context alarm (a Claude Code "Stop" hook).
# After every reply it checks how many tokens the chat is using.
# When the chat passes your limit, Claude stops and asks: Hand off / Not yet.
# Then it reminds you again every +100K tokens.
#
# Change your limit here (150_000, 200_000, 300_000 or 500_000),
# or set the environment variable CLAUDE_CONTEXT_LIMIT.
import json, sys, os

LIMIT = int(os.environ.get("CLAUDE_CONTEXT_LIMIT", 200_000))
STEP = 100_000

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
if data.get("stop_hook_active"):
    sys.exit(0)

path = data.get("transcript_path") or ""
if not os.path.isfile(path):
    sys.exit(0)

# The last reply's input size is how big the chat is right now.
used = 0
with open(path, encoding="utf-8", errors="ignore") as f:
    for line in f:
        if '"usage"' not in line:
            continue
        try:
            u = json.loads(line).get("message", {}).get("usage") or {}
        except Exception:
            continue
        t = (u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0)
             + u.get("cache_creation_input_tokens", 0))
        if t:
            used = t

if used < LIMIT:
    sys.exit(0)

# Remember the last warning per chat, so it only nags every +STEP tokens.
mark_dir = os.path.join(os.path.expanduser("~"), ".claude", "hooks", "warned")
os.makedirs(mark_dir, exist_ok=True)
mark = os.path.join(mark_dir, (data.get("session_id") or "x") + ".txt")
last = 0
if os.path.exists(mark):
    try:
        last = int(open(mark).read().strip() or 0)
    except Exception:
        last = 0
if last and used < last + STEP:
    sys.exit(0)
open(mark, "w").write(str(used))

print(json.dumps({
    "decision": "block",
    "reason": (f"This chat is now about {used // 1000}K tokens, past the {LIMIT // 1000}K limit the user set. "
               "Tell the user in one short line that this chat is getting long and costly. "
               "Then ask them, with two buttons, whether to hand off now: 'Hand off' or 'Not yet'. "
               "If they pick 'Hand off', use the handoff skill to write HANDOFF.md in this chat's folder. "
               "Do nothing else.")
}))
