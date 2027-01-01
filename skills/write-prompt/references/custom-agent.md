# A custom agent

- **Should it be an agent?** Yes when it needs its own tools or model, or makes long output that the chat does not need. When it must talk with the user or needs the chat, make a skill.
- **Tools:** with no `tools` field it gets every tool that a subagent can have. An agent that only looks gets `Read, Grep, Glob`. Bash can change files too. `disallowedTools: Bash(git push *)` takes away all of Bash.
- **The description is for the caller.** Say when to use it and what to send: the agent does not see the chat.
- **The body is its whole system prompt.** It also gets `CLAUDE.md`, unless `omitClaudeMd: true`, so do not repeat those rules.
- **Something is missing?** It cannot ask the user. Let it skip that item and name it in the reply, when the user gave no other rule.
- **The reply goes to the caller, not to the user.** Say what it must hold, in a few lines.
- **Model:** the one that the user named. Else the smallest that passes your test.
- **Fields:** camelCase, such as `maxTurns`. Claude Code ignores a wrong field name and gives no error. `name` and `description` are required. In a plugin, `permissionMode`, `hooks`, and `mcpServers` do nothing.
