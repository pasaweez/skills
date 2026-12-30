---
name: token-audit
description: Show where Claude Code tokens go, from the local session logs, then test one change at a time that uses fewer tokens and gives the same correct results.
when_to_use: The user asks where their tokens or usage limit go, why Claude Code uses so much, or how to use less, or wants to make a prompt, CLAUDE.md, skill, or subagent cheaper without worse results ("token หายไปไหน", "ใช้ token เยอะ", "ลด token", "ทำให้ prompt สั้นลง"). Skip it for the cost of an app that calls the Claude API.
---

# Token audit

Find the part that costs the most, change that part, and prove that the results are still right. Fewer tokens with worse results is a loss, because the work is done twice.

## 1. Measure

```sh
python3 <skill dir>/scripts/audit.py --days 7
```

Run it with `--days 30` too when the user wants a longer view. Claude Code deletes old logs, by default after 30 days. `--project <text>` and `--since`/`--until` narrow it.

The script reads the logs. Do not read them yourself: they are large, and they hold private text. Its output has project folder names, so do not publish it as it is.

How to read it:

- USD is the API list price, used as one unit for all kinds of tokens. It is not the user's bill. How a plan counts its limits is not known.
- The tables show the same money in different ways. Never add rows from two tables.
- "What fills the context" is an estimate from text length. The totals are not.
- If the script warns about a missing price, get it from the pricing page and fix `PRICES` before you use the totals.
- The cost of a part is not what you save. Say both, and mark the saving as a guess until you test it.
- The logs do not show if an answer was right.

## 2. Pick one part

Tell the user the 3 to 5 largest parts that can change, and pick one. Before you propose a change, read the setting or file that causes the cost. Check the Claude Code docs for a setting that you do not know.

| What the audit shows | Try | What can go wrong |
|---|---|---|
| Advisor costs a lot | Turn it off (`advisorModel`) | A hard task loses its second look |
| `result: Bash` or `result: Read` is large | Limit output in the script or command itself. Search first, then read a range | A cut hides the error line, and the command runs again |
| `CLAUDE.md`, skill list, tool names, or hooks are large | Remove rules that Claude follows without them. Move rules for one project to that project. Turn off plugins and MCP servers that are not used | A rule against a rare mistake looks useless until the mistake happens |
| Cache lost after idle time | End the session, or compact it, before a long break | A summary loses details |
| Cache lost, other | Look for what changed at that point: model, tools, plugins | |
| One subagent type costs a lot | See "Subagents" below | |
| Output is large | Lower effort, or ask for shorter reports | Less checking on hard tasks |

**Leave alone:** rules about safety, secrets, personal data, lost data, and production, unless the user names that rule. A test with a few runs cannot show that such a rule is not needed.

**Subagents.** A cheap subagent that is wrong costs more than an expensive one that is right. Count the whole job: the subagent, its check, and the work to repair it. Then try, in this order: a script in place of an agent, no agent for a small job, a clearer brief, a smaller model, a shorter start (fewer tools and rules).

**Mistakes cost tokens too.** Look for steps that run again and again: a command that fails first, a file that is read twice, a review that always finds the same thing. A better step, or a script, can save more than a shorter prompt.

## 3. Test it

Skip the test only when the change cannot affect results, such as a plugin that nobody used, or when the user decides without one. Then say "not tested".

1. **Write the plan first:** the change, the cases, how you check that a result is right, the number of runs, and the pass rule. Pass means: correct at least as often as before, and fewer tokens for each correct result. In a tie on tokens, keep the old version.
2. **Cases:** 4 or more real jobs of the user, with answers you can check. Add one where the removed part should matter. Keep one or two cases that you do not look at while you make the change.
3. **Tell the user the number of runs and a cost estimate,** from one first run. Get a yes before the rest, because it uses their limit.
4. **Run old and new** in turn, with the same model and effort. Give each run a new session and its own clean copy of the files, so that it cannot change the user's real files. `claude -p --output-format json` reports the tokens and the cost of a run.
5. **Check results** with a script when you can. If a model must judge, do not tell it which version it judges. First give the check one wrong answer, to see that it fails.
6. **Read the result:** correct answers, tokens for each correct answer, and spread, for old and new. With 4 of 4 correct, a version can still fail about half of the time. So say "no difference found in 4 runs", not "just as good".
7. **Doubt a good result:** can something other than your change explain it, such as the cache, an easier case, or a check that is too weak? Look at the runs before you trust the number.

## 4. Change, and look again

- Ask before you change a setting or a file that the user owns, and show the exact change. Keep a copy, or use git.
- Make one change at a time.
- After a week of normal work, run the audit again for the same number of days. Compare the part that you changed. Do not compare only the total, because the amount of work changes from week to week.
- Write down the change, the numbers, and the date where the project keeps its decisions. Keep failed tests too, so that nobody repeats them.
