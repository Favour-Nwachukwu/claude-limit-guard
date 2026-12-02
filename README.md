# Claude Limit Guard

Stop hitting your Claude limit. Set it up once and Claude watches your token use for you.

Made by [@favoritetechgal](https://x.com/favoritetechgal).

## What's inside

| Piece | What it does |
|---|---|
| **Context alarm** (`hooks/context_warn.py`) | After every reply it checks how big your chat is in tokens. When the chat passes your limit (200K by default), Claude stops and asks: **"Hand off now?"** with two buttons, **Hand off** or **Not yet**. Not yet? It asks again every +100K. |
| **Handoff skill** (`skills/handoff`) | On Hand off, Claude writes `HANDOFF.md`: goal, what's done, where it stopped, your rules, key files. Start a new chat, type `/handoff`, and Claude carries on from the same spot. |
| **Low usage skill** (`skills/low-usage`) | Keeps every message light: low effort by default, short answers, reads only what it needs, one or two web searches, builds only what you asked. |

Works in **Claude Code** (the terminal, or the Code tab in the Claude desktop app). Needs Python.

## Why it matters

Claude re-reads your whole chat on every message. A token is about 3/4 of a word.

| Chat size | Zone | What it means |
|---|---|---|
| 0 to 50K | Fresh | Cheap and sharp |
| 50K to 150K | Working | Normal for a real task |
| 150K to 250K | Heavy | 200K is about 150,000 words. Hand off here |
| 250K to 500K | Expensive | Every "ok thanks" costs what a fresh chat used to |
| 500K+ | Furnace | A whole bookshelf re-read on every message |

## Pick your limit

| Limit | Best for |
|---|---|
| 150K | $20 plan, hitting limits every day |
| **200K** | The best balance (default) |
| 300K | Long builds on a bigger plan |
| 500K | The most you should ever go |

## Install: the easy way

Open Claude Code and paste this (change the number if you want):

```
Install Claude Limit Guard from https://github.com/Favour-Nwachukwu/claude-limit-guard
1. Copy hooks/context_warn.py to ~/.claude/hooks/
2. Copy skills/handoff and skills/low-usage to ~/.claude/skills/
3. Add the Stop hook from settings-snippet.json to my ~/.claude/settings.json without removing anything already there. Use the full path to the hook file.
4. Set my limit to 200K (change LIMIT in context_warn.py).
Then tell me it's done.
```

## Install: by hand

1. Copy `hooks/context_warn.py` to `~/.claude/hooks/` (on Windows: `C:\Users\<you>\.claude\hooks\`).
2. Copy the two folders in `skills/` to `~/.claude/skills/`.
3. Add the hook from `settings-snippet.json` into `~/.claude/settings.json`. If you already have a `"hooks"` section, add the `"Stop"` part inside it.
4. To change the limit, edit `LIMIT = ...` at the top of `context_warn.py`.
5. Restart Claude Code.

## How to use it

- Just work. When the alarm fires, pick **Hand off**.
- Open a new chat in the same folder and type `/handoff`. Claude tells you where you stopped and asks to continue.
- Want to hand off early? Type `/handoff` any time.
- Check your chat size yourself with `/context`, and your plan limits with `/usage`.

## Good habits the tools can't do for you

1. Edit your message instead of sending "no, I meant...".
2. New topic, new chat.
3. Turn connectors on only in the chat that needs them.
4. Paste the 2 pages you need, not the 40-page PDF.
5. Stop a reply early when it goes the wrong way.
