# Does the clear-orders skill give better work from subagents?

**Answer: not shown.** Without the skill, Opus 5.6 already passed every made-up case. With the skill it also passed every case, and its prompts were 26% shorter. So the skill does no harm here, and we cannot claim that it prevents faults.

| | No skill | Skill, first text | Skill, final text |
|---|---|---|---|
| Runs where the subagent's files passed all checks | 18 of 18 | 27 of 27 | 9 of 9 |
| Mean prompt length, in characters | 2,097 | 1,553 | 1,550 |
| Mean cost of one run, in USD at API prices | 0.39 | 0.39 | 0.38 |
| Skill started before the first agent | - | 27 of 27 | 9 of 9 |

Then we went back to 4 real long sessions, just before a prompt that had a fault, and asked for the prompt again. These sessions are private, so only the counts are here.

| | No skill | First text, no line in `CLAUDE.md` | First text, with the line | Final text, with the line |
|---|---|---|---|---|
| Prompts with the old fault | 1 of 12 | not scored | 2 or 3 of 12 | 0 of 12 |
| Skill started | - | 4 of 12 | 8 of 12 | 10 of 12 |

Our limit for a real gain was 4 fewer faults in 12. The gap is 1, so chance explains it.

## Limits

- The 4 faults first came mostly from an older model, Opus 5.5. The newer one rarely makes them.
- The example in check 2 of the skill comes from one of the 4 replayed cases, so the 0 of 12 is easier than a new case would be.
- One person wrote the skill, the cases, and the scores. The first 24 replays were scored with the side hidden, the last 12 were not.
- One lead model (Opus 5.6, medium effort), one subagent model (Sonnet), chats in Thai, and one user's own long `CLAUDE.md`.
- The checks on shared names, size of the job, and what is already broken come from real logs, but no test shows that they help.

## Files

- `cases.py`: 9 cases, each with its chat and a check of the files that the subagent made. `sort` and `todo` were held out: their results did not change the text.
- `run.py`: `python3 run.py count:none:1 count:both:1`. It needs macOS (`sandbox-exec`), Claude Code, Node.js, and a `~/.claude/CLAUDE.md` that has the line in `ANCHOR`. It uses your account: about 0.40 USD for each run at API prices. It stops at 45 USD.
- `results/`: one file for each run. `results/round-1/` is the first text of the skill.
