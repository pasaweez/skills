# Does the write-prompt skill give better prompts, skills, agents, and CLAUDE.md files?

**Answer: the work is as good, and the files are smaller and hold fewer rules that the user never gave.** We cannot claim that the skill prevents failed work: both sides passed the same number of runs.

## 0.16.0: skills, custom agents, and CLAUDE.md

7 made-up chats, 2 runs for each side, and 4 more for each side of `label`. In 4 of the 7 cases a fresh Sonnet session then used the new file on data that the first agent never saw.

| | No skill | With the skill |
|---|---|---|
| Runs that passed all checks | 17 of 18 | 17 of 18 |
| Rules that the user never gave, in 10 skill and agent files (3 reads by a judge) | 64, 67, 64 | 12, 14, 12 |
| Mean size of the body, which loads each time, in characters | 2,255 | 996 |
| Mean size of the whole file, with notes for people in the frontmatter | 2,641 | 1,713 |
| Mean cost of one run, in USD at API prices (the first 14 runs) | 0.50 | 0.45 |

- **Extra rules:** a Sonnet judge listed them, and did not see which side made the file. They can do harm: the one failed run without the skill had an extra check for `lock_timeout`, and it flagged a file that was fine. With the skill, such ideas went to the user as a question in the reply.
- **The one failed run with the skill:** "The app closes when I open my invoice" got `bug`, not `billing`. The user's rule does not say if an invoice counts as money. The file told the agent to name such a message in its reply, and it did.
- **The start:** in 24 of 24 requests that need a check, the right skill started. For the 18 on prompts, skills, and agents it was `write-prompt`. For the 6 on `CLAUDE.md` it was the stand-in skill for that file, by its own description. In 20 requests that need no check, neither started. Each request was the first message of a session, with the line in `CLAUDE.md`.
- **Prompts for subagents:** the text of that part did not change. The 9 old cases were run once more, and all passed.

### Limits of 0.16.0

- A few runs, one lead model (Opus 5.6, medium effort), chats in Thai, and one user's own long `CLAUDE.md`. That file asks for notes in each file, so files without the skill can be longer here than for other people.
- Not each extra rule is bad. Some were useful, such as "stop when 0 tests ran" in the release skill.
- `CLAUDE.md` cases: both sides passed. In the `md` case, a small edit, the skill did not start in 2 of 2 runs. So no test shows that `claude-md.md` helps.
- The judge is one model, and its lists differ a little between reads.
- `review`: the later session could pick another model for the agent, so a pass does not show that Haiku is enough. `ship`: we check the file, and never run a release. `env`: we check that a block is there, and do not test the block.
- Not tested: the start in a long session, and the start without the line in `CLAUDE.md`.

### What changed between the rounds

- `results/0.16.0/first-text/`: the first text. A review by a fresh agent then found that "run it before you say it is done" could make an agent run a real release, and that the later session could still see the auto memory of the first one. We fixed both, and ran the cases with a later session again on both sides.
- `second-text/`: one new sentence told the agent to report an item when no rule settles a tie. In one run it then left a label empty. Now the sentence says: pick the nearest one and name it. We ran the skill and agent cases again.
- Three checks failed good files, or passed bad ones, and were fixed. `regrade.py` graded the saved runs again, but not `commit`, which cannot be made again from the files.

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
- `judge.py`: counts the extra rules in saved runs, 3 reads of each file. `regrade.py`: grades saved runs again after you change a check.
- `results/0.16.0/` and `results/0.15.0/`: one file for each run. `results/0.15.0/round-1/` is the first text of that skill.
