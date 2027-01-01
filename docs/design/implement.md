# Design of `implement`

Added in 0.17.0 on 2027-01-01. The user wants one skill for features and bug fixes, with few stops: "I do not want to sit at the screen and answer your questions all the time" (said in Thai, 2026-12-27). It should research first, as [pstack](https://github.com/cursor/plugins/tree/main/pstack) does.

It is a shorter form of a 10 step workflow that the user ran on real work 2 times. Trial 1 was a full feature. Trial 2 started at the build step, so only trial 1 used the first steps.

## Where each part comes from

**T1**, **T2** = seen in a trial. **S** = study, **V** = advice of a vendor or a known team, **O** = our opinion.

| Part | Why it is there | Source |
|---|---|---|
| Stop only before a step that cannot be undone | The first trial asked too often. "The human supervises asynchronously. Agents must stay unblocked", and irreversible actions "still require confirmation" | T1, V: pstack, `principle-never-block-on-the-human` |
| All questions in one message, with picks | The user does not sit at the screen. Most packs that we read ask one at a time. Nobody measured which is better | T1, O |
| Ask at all when the request has gaps | A setup of several agents that asks when it is unsure solved 69.40% of unclear tasks, more than one agent alone (abstract only) | S: [arXiv 2603.26233](https://arxiv.org/abs/2603.26233) |
| Read the CI files before the first push | A pull request put a preview on the live database | T2 |
| Ask which parts go in this release | 2 parts were built together and split late | T2 |
| The user stopped the run, and another agent says go on | It happened, and no rule covered it | T2 |
| `state.md` outside git, `decisions.md` in git | The work went on after a compaction. The user reads the choices at the end | T1 |
| A fresh agent reviews, without our opinion | In both trials it found real problems. An agent that judges its own work is the weak point | T1, T2, S: [arXiv 2611.05094](https://arxiv.org/abs/2611.05094) |
| Expected value from the rule, see the test fail | Tests by an agent often confirm what the code does now | O |
| Stop after the third failed fix | Our number. No source | O |
| Release to the smallest group first | | V: [Google SRE Workbook](https://sre.google/workbook/canarying-releases/) |
| 3 depths | Small work must not get files and gates. Most of the added cost of skills is too much procedure | S: [arXiv 2608.11888](https://arxiv.org/abs/2608.11888) |

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Size | `SKILL.md` has what each run needs. 4 files are read only at their step | The workflow had about 16,000 characters in its main file and 20,000 in the others. Long skills helped least ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670), weak: 5 tasks) |
| Left out: naming, code structure, comments | Not in the skill | The model knows them, and the repo has its own rules |
| Left out: time budgets for tests | Not in the skill | They were our own numbers, with no source |
| Left out: how to write a brief | Not in the skill | `write-prompt` in this plugin does it |
| Left out: parallel worktrees, and a skill that changes its own rules | Not built | No trial needed them |
| Start | Claude may start it alone | A merge into the main branch and a release still need a yes, so a wrong start does little harm |
| Rules of the user and the repo win | One line near the top | Some users want a yes to the concept first. The skill then puts it in the same message as the questions |
| A hook that blocks a release | Not here | A skill is only text, and an agent can skip it. Put a hard block in the repo: branch protection, or an environment in CI that needs an approval |

## What could break

- Change the table in "When to stop" with care. It is the part that keeps live data safe.
- The names of the 4 files are also in `SKILL.md`. Change both.

Tests and their limits: [spikes/implement](../../spikes/implement/README.md).
