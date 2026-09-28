---
name: save-conversation
description: Save the current Claude Code conversation as a markdown file in the conversations/ folder of this repository, so the history of how the project got here is kept. Use when the user says "save this conversation", "save our chat", or similar.
---

# Save conversation

Saves the current session to `conversations/` as readable markdown.

## Steps

1. Run the converter from the repository root:

   ```bash
   python3 .claude/skills/save-conversation/convert.py
   ```

   It picks the most recently modified session for this repository, and prints the path of the file it wrote, named `YYYY-MM-DD-<title>.md`.

2. Read the top of the new file. Check that it looks sensible and contains nothing private that should not be in a repository (passwords, tokens, personal details). The script already replaces email addresses and access tokens, but it cannot catch everything. If something needs removing, edit the file.

3. Tell the user the file name and roughly how long it is. Mention what is left out: tool output, hidden reasoning, system messages.

4. Ask whether to commit it. Do not push unless asked. If committing, use a branch other than `main` and follow the repository's normal workflow.

## Notes

- The session file is still being written while the conversation continues, so anything said after saving is not included. Saving again later creates or overwrites the file for that date and title.
- To save a specific older session, pass its `.jsonl` path as the first argument. Session files live in `~/.claude/projects/`.
- This skill is local to this repository. It is not installed for any other project.
