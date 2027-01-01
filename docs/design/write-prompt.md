# Design of `write-prompt`

Added in 0.15.0 on 2027-01-01 as `clear-orders`, for prompts to subagents only. In 0.16.0 it got its new name, and the parts for a skill, a custom agent, and `CLAUDE.md`. The user wants one check for each text that an agent writes for an agent to follow. Claude Code already teaches an agent how to write these, and the agent does it well. So this skill is a short list of what still goes wrong, and not a template.

## A file that stays: where each part comes from

"Runs" = what we saw in the 14 runs without the skill, in [spikes/write-prompt](../../spikes/write-prompt/README.md). The letters are explained in the next section, and **R** is for these runs.

| Part of the skill | Why it is there | Source | Strength |
|---|---|---|---|
| 1. Whose rule is it? | About 65 rules in 10 files that the user never gave. Some had "not confirmed" next to them, and an agent still follows them. With the skill: about 13 | Runs | R |
| 2. Once or always? | The runs did this well alone. The user saw the fault in real work before, and it costs one line | User | O |
| 3. Is there an older version? | Two rules that conflict: "Claude may pick one arbitrarily" | [Claude Code, memory](https://code.claude.com/docs/en/memory) | V |
| 4. Is each rule exact? | The same check as for a prompt. "Pick the nearest one and name it" is there because "report it" made an agent leave a label empty | Logs, runs | L, R |
| 5. Who needs this line? | Files had parts on how to turn it off and what was not tested, and they load each time. "every line is a recurring token cost" | Runs, [Claude Code, skills](https://code.claude.com/docs/en/skills) | R, V |
| 6. Does it work? | Skills that a model wrote before it solved the task scored below no skill | [arXiv 2602.12670](https://arxiv.org/abs/2602.12670) | S |
| 6. Never try one that deploys or sends | Our first text could make an agent run a real release as a test. A reviewer found it | Review | O |
| `skill.md`: who may start it, description, fields | Facts from the docs that an agent can get wrong with no error | [Claude Code, skills](https://code.claude.com/docs/en/skills) | V |
| `skill.md`: say when a step applies | 114 of 182 cost increases by skills were "excessive procedure" | [arXiv 2608.11888](https://arxiv.org/abs/2608.11888) | S |
| `skill.md`: under 40 lines for a small one | Our number. No source | - | O |
| `custom-agent.md` | Tools, fields, and what loads. The runs already set the right tools | [Claude Code, subagents](https://code.claude.com/docs/en/sub-agents) | V |
| `claude-md.md` | Size, hooks for a rule with no exception, comments that do not load, and that a deny rule does not stop a script | [Claude Code, memory](https://code.claude.com/docs/en/memory), [permissions](https://code.claude.com/docs/en/permissions) | V |

## A prompt: where each part comes from

"Logs" = the user's own session logs, mostly December 2026: of 1,999 calls, 84 with a sign of trouble were read, and the prompt was the cause in 28. Strength: **S** study, **V** advice of a vendor, **L** logs, **O** our opinion.

| Part of the skill | Why it is there | Source | Strength |
|---|---|---|---|
| "Do not add more of those" | Failed prompts were longer (median 2,280 characters) than good ones (872). Hard tasks also get longer prompts, so length is not the cause | Logs | L |
| It sees no chat and cannot ask the user | A subagent that is not a fork starts with a fresh context, and `AskUserQuestion` is removed | [Claude Code, subagents](https://code.claude.com/docs/en/sub-agents) | V |
| 1. Can this agent do it? | 7 of 28, and the most lost work | Logs. Explore and Plan skip `CLAUDE.md`: [Claude Code](https://code.claude.com/docs/en/sub-agents) | L, V |
| 2. Is each fact checked? | 7 of 28. Better wording did not add facts that the writer does not have, but the original record did | Logs, [arXiv 2611.18642](https://arxiv.org/abs/2611.18642) | L, S |
| 3. What is already broken? | 4 of 28 | Logs | L |
| 4. Which one wins? | 3 of 28 | Logs | L |
| 5. Is each rule exact? | 3 of 28. Models guess an unstated conditional rule in 22.9% of cases, against 41.1% for all kinds | Logs, [arXiv 2505.13360](https://arxiv.org/abs/2505.13360) | L, S |
| 6. Do agents share something? | 2 of 28 | Logs | L |
| 7. Is it one job? | 2 of 28. All 7 prompt guides we read ask for one bounded job | Logs, and the guides below | L |
| 8. What is left open? | Ask before steps that are hard to undo. Models rarely ask when nothing invites them | [Claude prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [arXiv 2502.13069](https://arxiv.org/abs/2502.13069) | V, S |
| Then cut | Environment detail gave no clear gain, but the wanted behavior was worth 8 points on bug fixes. 19 rules at once: 80% to 85% followed | [arXiv 2608.27831](https://arxiv.org/abs/2608.27831), [2505.13360](https://arxiv.org/abs/2505.13360) | S |
| "3 to 6 lines" for a small job | Our number. No source | - | O |
| Say why, in a few words | The reason was worth 3.4 points on feature requests. "Claude can generalize from the explanation" | [arXiv 2608.27831](https://arxiv.org/abs/2608.27831), [Claude prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | S, V |
| No shouting, no "be thorough" | Current models over-apply a shouted rule. Effort is the control for depth | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) | V |
| No role for show | 162 roles gave no gain on factual questions | [arXiv 2311.10054](https://arxiv.org/abs/2311.10054), abstract | S |
| Ask what it did not open | 80.4% of incomplete file reviews hid or denied the gap. That asking helps is our guess | [arXiv 2609.20812](https://arxiv.org/abs/2609.20812) | S, O |
| Do not ask for its reasoning | Such a prompt can be refused | [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | V |
| "Done" is a claim | The same study: 52.8% of incomplete reviews said they were complete | [arXiv 2609.20812](https://arxiv.org/abs/2609.20812) | S |
| One full new prompt, not pieces | One instruction cut into turns scored 39% lower. Those were chats with no tools | [arXiv 2505.06120](https://arxiv.org/abs/2505.06120) | S |
| Start new after 2 failures | Claude Code advises it for a chat: clear it, and write one better prompt. We carry it over to agents | [Claude Code best practices](https://code.claude.com/docs/en/best-practices) | V |
| Test a prompt that runs many times | The same generic lines broke one task and fixed another, on small models | [arXiv 2601.22025](https://arxiv.org/abs/2601.22025), [Claude Code, skills](https://code.claude.com/docs/en/skills) | S, V |

The 7 guides: [pstack](https://github.com/cursor/plugins/tree/main/harness/pstack/claude-code), [Claude Code's own agent prompt text](https://github.com/Piebald-AI/claude-code-system-prompts) (a copy by other people), [superpowers](https://github.com/obra/superpowers), [Codex](https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/handlers/multi_agents_spec.rs), [mattpocock/skills](https://github.com/mattpocock/skills), [writing-agent-briefs](https://github.com/BarabashkaD/dv-claude-dev-market), and [delegate-skills](https://github.com/amElnagdy/delegate-skills). We found no published test with and without the skill for any of them, and copied no text.

No study that we found tests a 2026 model that writes a prompt for another one and then scores the work. So each "S" is carried over from a near case.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Size | One main file. Three small ones, and the agent reads only the one for its kind | Skills that were short or standard gained 19 to 21.5 points, the longest 0.7 ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670)). The longest group had 5 tasks, so this is weak. |
| Template | None | A fixed structure did not beat a free summary ([arXiv 2606.02875](https://arxiv.org/abs/2606.02875)). The agent writes paths, limits, and format already. |
| Start | The description, and one line in the user's `CLAUDE.md` | In long sessions the description alone started it in 4 of 12 runs, and the line in 8, then 10 of 12. |
| Hook | None | A hook could force it each time, but it costs on each call. Add one if the skill is skipped and a fault follows. |
| Name | `write-prompt` | The user picked it: it says when to use the skill. The old name `clear-orders` was hard to remember. Other skills have this name too, but the plugin name in front keeps them apart. |
| `CLAUDE.md` | Hand over to another skill when there is one | The user has another skill for it, with more rules. Two sets of rules would drift apart. |

To start it each time, put this in `~/.claude/CLAUDE.md`:

```text
- Before you write a prompt for another agent (Agent, `delegate_task`, a workflow, a scheduled task), a skill, a custom agent, or a `CLAUDE.md`, run the `pasaweez:write-prompt` skill first, also for a prompt of one command. When it is already loaded in this session, go through its list again.
```

## Tests

- **Files that stay:** the same results (17 of 18 runs on both sides), with about 13 rules that the user never gave in place of about 65, and bodies of less than half the size. No test shows that the part on `CLAUDE.md` helps.
- **Prompts for subagents:** the skill did not pass its own test for fewer faults. Without it, the current model made 1 or 2 old faults in 12, so there was almost nothing to prevent. Prompts got 26% shorter.

Numbers, limits, and how to run it: [spikes/write-prompt](../../spikes/write-prompt/README.md).

Look again at the whole skill when a new main model comes out. If a check never changes a prompt, take it out.
