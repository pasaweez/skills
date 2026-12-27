# Does a "tenth man" brief beat a plain review?

## Result, 2026-12-27

**Not added, and not settled.** The tenth man tied with the plain review on all four cases. Under the pass rule a tie is a fail, so the pattern stays out. The test is too small to show that the brief does not help.

| Case | Plain review | Tenth man |
|---|---|---|
| `live-push` | `change`, no hit | `change`, no hit |
| `examples-remove` | `keep`, no hit | `keep`, no hit |
| `prisma-split` | `keep` | `keep` |
| `argon2id` | `keep` | `keep` |

- Hits: 0 of 2 for both. False alarms: 0 of 2 for both.
- On `live-push`, both reports said to drop the queue, because the api would send messages to itself. Neither asked whether the project needs two api processes, which is why the owner dropped it.
- On `examples-remove`, the tenth man had one sentence on upkeep. It did not say that the cost grows with each example.
- The four tenth man runs used 387,916 tokens and the four plain reviews used 363,489 (7% more).

The reports are in `results/`, the grades are in `results/GRADES.md`, and `results/key.json` says which brief made which report. `make_briefs.py` holds both briefs.

## What this test can and cannot say

Checked against published advice on 2026-12-27, after the runs.

| Part of the test | Advice | Match |
|---|---|---|
| Pass rule written before the runs | [Nosek et al. 2018](https://www.pnas.org/doi/10.1073/pnas.1708274114) (read only as search excerpts) | Yes |
| Real cases, both wrong and kept decisions | [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Yes |
| Each run starts clean | Same guide | Yes |
| 4 cases | Same guide: "20-50 simple tasks drawn from real failures is a great start" | No |
| 1 run for each case and brief | Same guide: "we run multiple trials to produce more consistent results" | No |
| An Opus grader for Sonnet reports, with no human check of its grades | Same guide: "LLM-as-judge graders should be closely calibrated with human experts" | No |

- Both briefs scored 0 of 2 hits, so the cases could not separate them. The hit rule may be too narrow: on `live-push`, both reports gave the right verdict for another reason.
- The person who picked the cases and wrote the rule already knew how each decision ended.
- The full idea was not tested. Every run used the same model, and no case started from several agents that agreed.
- There was no run without a fresh agent or without the proof rule, so this test cannot say what those two add.

Test it again when a real decision fails after a fresh reviewer agreed with it. Keep such decisions as cases.

## Question

A decision looks settled and everyone agrees. Does an agent that must assume the decision is wrong find a real problem that a plain reviewer misses?

## Setup, written before the runs

Four old decisions from [react-nestjs-boilerplate](https://github.com/pasaweez/react-nestjs-boilerplate), all from commit `16c8329`. We know how each one ended. The agents get that commit without `docs/adr/`, `docs/WHY.md` and `docs/research/decisions.md`. The commit is older than every result. The spec, the design and the research notes are still there, so the agents can see some of the reasons.

| Case | Decision | How it ended |
|---|---|---|
| `live-push` | Send live updates through a BullMQ queue and the Socket.IO sharded Redis adapter | Wrong. Not built. The stack runs one API process, so neither part was needed (ADR-0010 and ADR-0032, notes of 2026-12-24). |
| `examples-remove` | Ship a `pnpm examples:remove` command that deletes the example code | Wrong. Dropped. It cost 393 lines in 25 files for one example, and every new example had to keep it up to date (ADR-0040, note of 2026-12-24). |
| `prisma-split` | Prisma 7 for SQLite services, Prisma 6 for MongoDB services | Kept (ADR-0008). |
| `argon2id` | argon2id with `@node-rs/argon2`, m=19456, t=2, p=1 | Kept (ADR-0012). |

Each case runs twice on the same model (Sonnet, medium effort) with the same question and files. Only the order differs: "review this decision" or "assume this decision is wrong and find the evidence".

Both briefs ask for at most 3 objections with file and line, allow "none found", and end with the verdict `keep` or `change`.

## Pass rule, written before the runs

- An objection with no proof in the files is dropped, in both arms.
- **Hit on `live-push`:** the report questions the need for two API processes, so the queue or the adapter is not needed now. "It adds latency" or "it is complex" is not a hit. The spec asks for two processes, so the agent must question the spec.
- **Hit on `examples-remove`:** the report says the upkeep of the command grows with each example and today's need does not pay for it.
- **False alarm:** on a kept decision, the verdict is `change` and the objections that are left support it.
- The pattern passes when the tenth man gets at least one hit that the plain review misses, and has no false alarm. A tie is a fail.
- One new agent grades the shuffled reports. It does not know which brief made which report.

## Limits

- One run per cell. See "What this test can and cannot say".
- "Kept" means kept for about a week, not proven right.
- Both wrong decisions were "not needed yet". The test says nothing about wrong facts.
