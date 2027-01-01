# CLAUDE.md, AGENTS.md, and rules files

- **Does each session need it?** Only some files: `.claude/rules/` with `paths`. Many steps, or one kind of work: a skill. Can be found in the files: leave it out.
- **No exception allowed?** Text is not enforced. Use a deny rule in `permissions` or a `PreToolUse` hook, and tell the user. For a file, a deny rule does not stop a script that opens it: turn on the sandbox too.
- **Write it so that a person can check it:** "Run `npm test` before you commit", not "test your changes".
- **Change an old line before you add one.** Then look for a second rule that now says something else: Claude may follow either one.
- **No history.** A reason stays only when it changes what the agent does. A note for people goes in `<!-- -->` on its own line: Claude Code removes it before the file loads.
- **Under 200 lines.** After the edit, check that each old rule is still there.
