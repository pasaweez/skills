---
name: clear-orders
description: Checks a prompt that you write for another agent, for the faults that made real briefs fail. Use each time before you start or message a subagent (Agent, Task, delegate_task), write a workflow or scheduled task prompt, or write a prompt the user will give to an agent, also when the task looks easy.
when_to_use: You are about to write a prompt or brief for another agent, or the user says "write a prompt", "brief an agent", "improve this prompt", "เขียน prompt", "สั่ง agent", "ปรับ prompt". Skip it for a prompt for an image or video model. Already loaded in this session - use its checks again, do not load it again.
---

# Clear orders

You already write the goal, paths, scope, and reply format well. Do not add more of those. This list is for what gets missed, mostly late in a long session.

The agent sees its prompt and the files. It does not see this chat (only a fork does), and it cannot ask the user.

## Before you send

Check each line. Write into the prompt only what applies.

1. **Can this agent do it?** Read its definition or description: may it write, run commands, use the web? Which fields must each item have? Explore and Plan cannot write files, and they do not get `CLAUDE.md`. If it cannot do a part, pick another agent or do that part yourself.
2. **Is each fact checked?** Go through the facts one by one, first the reasons to drop an option ("X needs Postgres, so leave it out"). What a library, tool, or API can do is memory, unless you opened its docs in this chat. Seen in a file or output: give the path. From memory, a guess of the user, or another agent: write `Not checked: <fact>. Check it in <source> first. If it is wrong, say so and follow the source.`
3. **What is already broken?** Name the tests that fail now, services that are not there, and locks. Then "done" means no new failures.
4. **Which one wins?** When the chat changed something that a file still says, write the new value and "this wins over <file>". For a list of decisions, mark which ones the user made and which ones you made.
5. **Is each rule exact?** For a count, a label, or a filter: say what is in, what is out, who wins a tie, and give one example with its answer.
6. **Do agents share something?** Give all of them the same exact names, ids, and file owners.
7. **Is it one job?** Split it, or say what to save or commit after each part, and when to stop and report.
8. **What is left open?** Decide what the user would care about. Let the agent choose the rest and report it. Tell it: before a step that is hard to undo, or when a missing fact would change the result, stop and return the question.

## Then cut

- Cut what the agent finds by itself, does anyway, or does not need for its part. A small job needs 3 to 6 lines.
- Say why in a few words. Leave out shouting, "be thorough", and a role for show.
- Ask for evidence: what it ran with the output, what it did not open or test, and what it guessed. Do not ask it to write out its reasoning.

## After it reports

- "Done" is a claim. Check the files or run the check yourself.
- If it failed, find the cause and change that line. Send one full new prompt, not facts in pieces. After 2 failures, start a new agent with one better prompt that has what you learned.
- For a prompt that will run many times, test it with and without the change before you keep it.
