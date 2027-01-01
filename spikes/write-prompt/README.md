# Does the write-prompt skill give better prompts, skills, agents, and CLAUDE.md files?

**Answer: the work is as good, and the files are smaller and hold fewer rules that the user never gave.** All runs passed on both sides, so we cannot claim that the skill prevents failed work.

## 0.16.0: skills, custom agents, and CLAUDE.md

7 made-up chats, 2 runs for each side. In 4 of them a fresh Sonnet session then used the new file on data that the first agent never saw.

| | No skill | With the skill |
|---|---|---|
| Runs that passed all checks | 14 of 14 | 14 of 14 |
| Rules that the user never gave, in the 10 skill and agent files | 51 | 7 |
| Mean size of a skill or agent body, in characters | 2,237 | 982 |
| Mean cost of one run, in USD at API prices | 0.58 | 0.45 |

- **Extra rules:** a Sonnet judge listed them, and did not see which side made the file. Example: without the skill, a file said that travel to a client counts as `client`, "not confirmed by the owner". The next agent follows such a line. With the skill, the question went to the user in the reply.
- **The start:** the skill started, or handed over to another skill for `CLAUDE.md`, in 24 of 24 requests that need it, and in 0 of 20 that do not. Each request was the first message of a session, with the line in `CLAUDE.md`.
- **Prompts for subagents:** the text of that part did not change. The 9 old cases were run once more, and all passed.

### Limits of 0.16.0

- A few runs, one lead model (Opus 5.6, medium effort), chats in Thai, and one user's own long `CLAUDE.md`. That file asks for notes in each file, so files without the skill can be longer here than for other people.
- For `CLAUDE.md` the skill made no difference: both sides passed, with the same size. In 1 of 4 of those runs it did not start.
- One judge read each file once. It can miss a rule or count one too many. 4 of the 7 left are in one file.
- Not each extra rule is bad. Some were useful, such as "stop when 0 tests ran" in the release skill. With the skill, the user hears less about such ideas in the file, and must read them in the reply.
- Not tested: the start in a long session, and the start without the line in `CLAUDE.md`.
- Two checks were wrong at first and failed good files (`ship` keeps its steps in `RELEASE.md`, and `md` gave a reason or a comment that does not load). We fixed the checks and graded all saved runs again with `regrade.py`.

## 0.15.0: prompts for subagents

Result of 0.15.0, when the skill was named `clear-orders` and covered only prompts for subagents. **Not shown.** Without the skill, Opus 5.6 already passed every made-up case. With the skill it also passed every case, and its prompts were 26% shorter. The first text has 18 runs with the line in `CLAUDE.md` and 9 without it. So the skill does no harm here, and we cannot claim that it prevents faults.

| | No skill | Skill, first text | Skill, final text |
|---|---|---|---|
| Runs where the files at the end passed all checks | 18 of 18 | 27 of 27 | 9 of 9 |
| Prompt characters in one run, all agents (mean of the 9 cases) | 2,097 | 1,553 | 1,550 |
| Mean cost of one run, in USD at API prices | 0.39 | 0.39 | 0.38 |
| Skill started before the first agent | - | 27 of 27 | 9 of 9 |

Then we went back to 4 real long sessions, just before a prompt that had a fault, and asked for the prompt again. These sessions are private, so only the counts are here.

| | No skill | First text, no line in `CLAUDE.md` | First text, with the line | Final text, with the line |
|---|---|---|---|---|
| Prompts with the old fault | 1 or 2 of 12 | not fully scored, at least 1 with the skill loaded | 2 or 3 of 12 | 0 of 12 |
| Skill started | - | 4 of 12 | 8 of 12 | 10 of 12 |

Our limit for a real gain was 4 fewer faults in 12. The gap is 1 or 2, so chance explains it.

### Limits of 0.15.0

- The 4 faults first came mostly from an older model, Opus 5.5. The newer one rarely makes them.
- The example in check 2 of the skill comes from one of the 4 replayed cases, so the 0 of 12 is easier than a new case would be.
- One person wrote the skill, the cases, and the scores. The first 24 replays were scored with the side hidden, the last 12 were not.
- One lead model (Opus 5.6, medium effort), one subagent model (Sonnet), chats in Thai, and one user's own long `CLAUDE.md`.
- `two` is weak: in most runs the lead had drafted the data before the agents started. In `receiver` the agent had filed the sources in an earlier turn. In `todo` the lead writes the file, because Explore cannot.
- After the last round, a review changed three sentences of the skill (the fork, when to stop, and what to do after 2 failures). Only 4 made-up cases were run again with them: all passed.
- The checks on shared names, size of the job, and what is already broken come from real logs, but no test shows that they help.

## Files

- `cases.py`: 9 cases for a prompt to a subagent, each with its chat and a check of the files at the end. `sort` and `todo` were held out: their results did not change the text.
- `cases_files.py`: 7 cases for a skill, a custom agent, and `CLAUDE.md`.
- `run.py`: `OUT=new python3 run.py label:none:1 label:both:1`. It needs macOS (`sandbox-exec`), Claude Code, Node.js, and a `~/.claude/CLAUDE.md` that has the line in `ANCHOR`. It uses your account: about 0.50 USD for each run at API prices. It stops at 20 USD.
- `start.py`: `OUT=new python3 start.py both 1`. Does the skill start when it should?
- `judge.py`: counts the extra rules in saved runs. `regrade.py`: grades saved runs again after you change a check.
- `results/0.16.0/` and `results/0.15.0/`: one file for each run. `results/0.15.0/round-1/` is the first text of that skill.
