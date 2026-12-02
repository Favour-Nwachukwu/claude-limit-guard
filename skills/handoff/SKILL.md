---
name: handoff
description: Save or resume a chat handoff in the current project folder. Use when the user types /handoff, says "handoff" or "hand off", picks "Hand off" after the context alarm, or starts a new chat and wants to continue where the last chat stopped.
---

# Handoff

The handoff file lives in the current chat's working folder, always named `HANDOFF.md`. One file per folder; each new handoff replaces the old one.

**Chats with no project folder:** if the working folder is temporary (it gets deleted with the chat), save instead to a `Claude Handoffs` folder in the user's Documents, as `YYYY-MM-DD_short-topic.md`. In resume mode for such a chat, list that folder newest first and ask which one to continue.

## Decide which mode

- **Resume mode:** this chat is new or short AND `HANDOFF.md` exists in the working folder.
- **Save mode:** everything else (a long chat, or the user picked "Hand off" after the alarm).
- If it's unclear, ask with two buttons: "Continue from handoff" / "Save a handoff".

## Save mode

1. Write `HANDOFF.md` (overwrite if it exists). Keep it under about 80 lines:
   - **Goal:** what this chat was working on, in one or two lines.
   - **Done:** what was built or changed, with file paths.
   - **Where I stopped:** the exact next step, and anything half-finished.
   - **Open questions / waiting on the user.**
   - **Rules and preferences** the user gave in this chat.
   - **Key paths, links, commands.**
   - Never write passwords, API keys or tokens. Say "stored in .env" instead.
2. Tell the user in 2 or 3 lines: where it's saved, and that the next step is to start a new chat in the same folder and type `/handoff`.

## Resume mode

1. Read `HANDOFF.md`.
2. Reply in 3 or 4 lines: what the project is, where it stopped, and the next step.
3. Ask: "Continue with <next step>?" Then carry on.
4. Follow the rules and preferences listed in the file.
