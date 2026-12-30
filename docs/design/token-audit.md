# Design of `token-audit`

Added in 0.11.0 on 2026-12-30. The user wanted to see where tokens go, and then to use fewer with the same correctness: shorter prompts, no rules for things the model does well alone, steps with fewer mistakes, and subagents that are worth their cost.

## Do we need it?

We measured one Mac with heavy use, for 7 days, at API list prices.

- 17% was calls to the advisor. Those tokens are not in the top-level `usage` of the logs, so a simple count misses them.
- 21% was Bash output in the context. 21% of the results held 66% of the text.
- The script does this without a model.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Reading logs | A script, not an agent | The logs can be several GB. The script needs about 5 seconds for a week of them |
| Unit | API list price in USD | A cache read costs 1/20 to 1/40 of new input on the newest models, so a plain token count hides what is expensive |
| Prices | A table in the script, with a warning for an unknown model | No network, and no silent zero |
| Context size | The last step of a call | A call with an advisor adds up two requests. Without this, the next call looks like a lost cache |
| Test | Always correctness and tokens together | This is the part we did not find in the READMEs of similar tools |
| Safety rules | Not a target | With 4 of 4 correct runs, the real failure rate can still be 53% (95% limit, 1 - 0.05^(1/4)) |
| Dashboard, database, hooks | Not built | The tables are enough to pick one part |

## Similar tools, READMEs read on 2026-12-30

[claude-optimize](https://github.com/tomnguyenthebao/claude-optimize), [claude-code-tokenomics](https://github.com/hcharper/claude-code-tokenomics), [claude-token-audit](https://github.com/nbourdin/claude-token-audit), [claude-token-analyzer](https://github.com/li195111/claude-token-analyzer), and [claude-context-optimizer](https://github.com/egorfedorov/claude-context-optimizer). All of them measure. We did not read their code, and we copied none.

## Sources

- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), read 2026-12-30.
- [Advisor](https://code.claude.com/docs/en/advisor), read 2026-12-30: "The advisor model's own read of the conversation is not cached."

## Tests, 2026-12-30

| Test | Result |
|---|---|
| `test_audit.py`: made-up logs with known totals | Passes. It covers copied sessions, repeated lines, the advisor, idle time, the higher Haiku price, and an unknown model |
| Daily totals against T3 Code's own count, 30 days | A first version of the same calculation was within about 2 USD on each full day. The released script gives the same 7-day total as that version |
| "ทำไมอาทิตย์นี้ใช้ token เยอะ" in a new session, Sonnet 5.6 at medium effort, one run | The skill started by itself, ran the script for this week and the week before, named the causes, and asked before the next step. It changed no settings. Cost: 0.34 USD |

Not tested: steps 2 to 4 on a real change, Linux and Windows, and logs from other Claude Code versions than the ones on this Mac.
