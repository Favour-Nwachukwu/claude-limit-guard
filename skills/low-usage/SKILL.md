---
name: low-usage
description: Keep Claude usage low. Use at the start of any build, question or research request, or when the user says "save usage", "low effort" or "my limit is running out". Keeps effort low and the work lean.
---

# Low usage mode

## 1. Effort
- Default to **low** effort for builds, questions and research.
- Raise effort only if the user asks, or a low-effort attempt clearly failed. Ask first.

## 2. Work lean
- Answer short. No long recaps, no repeated lists.
- Read only the part of a file you need. Search before reading.
- No subagents or extra sessions unless the user asks.
- Web research: one or two searches, not more, unless asked.
- Build only what was asked. No extras.

## 3. Remind the user (once per chat, only when relevant)
- New task? Start a new chat instead of continuing a long one.
- Turn on a connector only in the chat that needs it.
