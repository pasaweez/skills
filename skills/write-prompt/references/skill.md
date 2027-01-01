# A skill

- **Who may start it?** When it deploys, sends, pays, or deletes, or the user wants to pick the time: `disable-model-invocation: true`. Else Claude can start it alone.
- **The description decides if it starts.** Say what it does, then when to use it, with the words that the user says, in the user's language. Put the main use first. Name a near case to skip. `description` plus `when_to_use` is cut at 1,536 characters.
- **Body: only what Claude does not know.** Your user's rules, exact commands, and traps. No general advice, and no steps that Claude does anyway. Most small skills need under 40 lines.
- **Say when a step applies.** "Always verify X" runs each time, also when it is no use.
- **One file first.** Add `references/` only for a part that some runs do not need, and say when to read it. Put work that must be the same each time in a script.
- **Fields:** lowercase with hyphens, except `when_to_use`. Claude Code ignores a wrong field name and gives no error. `---` must be the first line of the file.
- **Test two things apart:** it starts on a request that needs it, and not on a near one; and the result is right.
- It must start in the middle of a long session? A description alone is often not enough. Offer the user one line in `CLAUDE.md`.
