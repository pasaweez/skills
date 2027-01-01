---
name: write-prompt
description: Checks text that you write for an agent to follow - a prompt for a subagent, a skill, a custom agent, or CLAUDE.md - for the faults that made real ones fail. Use each time before you start or message a subagent (Agent, Task, delegate_task), write a workflow or scheduled task prompt, write a prompt the user will give to an agent, or create or change a SKILL.md, a file in an agents folder, CLAUDE.md, AGENTS.md, or a rules file, also when the task looks easy.
when_to_use: You are about to write for another agent, or the user says "write a prompt", "brief an agent", "improve this prompt", "make a skill", "make a custom agent", "add a rule", "เขียน prompt", "สั่ง agent", "ปรับ prompt", "ทำ skill", "ทำ agent", "แก้ CLAUDE.md". Skip it for a typo, and for a prompt for an image or video model. Already loaded in this session - use its checks again, do not load it again.
---

# Write prompt

You already write the goal, paths, scope, and reply format well. Do not add more of those. This list is for what gets missed.

| You write | Use |
|---|---|
| A prompt for a subagent, a workflow, a scheduled task, or a prompt the user will paste | "A prompt" below |
| A skill | "A file that stays" below, then [skill.md](references/skill.md) |
| A custom agent | "A file that stays" below, then [custom-agent.md](references/custom-agent.md) |
| `CLAUDE.md`, `AGENTS.md`, or a rules file | Is there another skill for editing these files? Use that one and stop here. If not: "A file that stays" below, then [claude-md.md](references/claude-md.md) |

## A file that stays

An agent that never saw this chat will follow it, in work that you cannot see now. Each line costs tokens every time it loads.

1. **Whose rule is it?** Write only rules that the user said or that a file shows. A case that the user did not settle: leave it out of the file, and ask about it in your reply. Do not write your own answer with "not confirmed" next to it: the agent will follow it.
2. **Once or always?** An order for this task only is not a rule.
3. **Is there an older version?** Change the old line, also in the other file that says it. One fact has one place, and the rest link to it.
4. **Is each rule exact?** For a label, a count, or a filter: write who wins a tie, when the user said it. When not, let the agent pick the nearest one and name the item in its reply, and ask the user in yours.
5. **Who needs this line?** Notes for people (how to run it, how to turn it off, why it was made, what is not tested) do not go in the body, which loads each time. Put them in a `#` comment in the frontmatter, in `<!-- -->` on its own line in `CLAUDE.md`, or in your reply.
6. **Does it work?** Try it in a new session with a real request, before you say it is done. Never try one that deploys, sends, pays, or deletes: use a dry run or test data. If you cannot, say that it is not tested.

## A prompt: before you send it

The agent sees its prompt and the files. It does not see this chat (only a fork does), and it cannot ask the user.

Check each line. Write into the prompt only what applies.

1. **Can this agent do it?** Read its definition or description: may it write, run commands, use the web? Which fields must each item have? Explore and Plan cannot write files, and they do not get `CLAUDE.md`. If it cannot do a part, pick another agent or do that part yourself.
2. **Is each fact checked?** Go through the facts one by one, first the reasons to drop an option ("X needs Postgres, so leave it out"). What a library, tool, or API can do is memory, unless you opened its docs in this chat. Seen in a file or output: give the path. From memory, a guess of the user, or another agent: write `Not checked: <fact>. Check it in <source> first. If it is wrong, say so and follow the source.`
3. **What is already broken?** Name the tests that fail now, services that are not there, and locks. Then "done" means no new failures.
4. **Which one wins?** When the chat changed something that a file still says, write the new value and "this wins over <file>". For a list of decisions, mark which ones the user made and which ones you made.
5. **Is each rule exact?** For a count, a label, or a filter: say what is in, what is out, who wins a tie, and give one example with its answer.
6. **Do agents share something?** Give all of them the same exact names, ids, and file owners.
7. **Is it one job?** Split it, or say what to save or commit after each part, and when to stop and report.
8. **What is left open?** Decide what the user would care about. Let the agent choose the rest and report it. Tell it: before a step that is hard to undo, or when a missing fact would change the result, stop and return the question.

### Then cut

- Cut what the agent finds by itself, does anyway, or does not need for its part. A small job needs 3 to 6 lines.
- Say why in a few words. Leave out shouting, "be thorough", and a role for show.
- Ask for evidence: what it ran with the output, what it did not open or test, and what it guessed. Do not ask it to write out its reasoning.

### After it reports

- "Done" is a claim. Check the files or run the check yourself.
- If it failed, find the cause and change that line. Send one full new prompt, not facts in pieces. After 2 failures, start a new agent with one better prompt that has what you learned.
- For a prompt that will run many times, test it with and without the change before you keep it.
