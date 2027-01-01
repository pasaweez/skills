# Proof

Read this at step 5, and at step 4 when you pick tests.

## Which test

- Start from what can go wrong, not from a ratio or a coverage number. Use the smallest test where that failure can really happen.
- A calculation or a condition: unit. A query, a schema, or 2 requests at the same time: integration with the real database. Sign-in, config, and the main path with money or data: end to end.
- Cases: one for each group that the system treats the same way, both sides of each limit, and one for each reason to refuse.
- Stop when each rule and risk has a test that can fail, and the next case repeats an old one.
- A test that fails only sometimes is not a pass. Do not run it again until it is green.

## Use the real thing

| Kind | How |
|---|---|
| Web or app | Click through each state: loading, empty, error, success. Look at the screen |
| API | Call it as a real client |
| Library or CLI | Install it in an empty project |
| Data or script | Run it on a copy, then compare the totals |
| Infrastructure | Dry run, then try a restore |

Also do it twice, and cut the connection in the middle. Never use live data for a test without a yes.

## The table

Put it in the pull request.

| Rule | Result | Proof |
|---|---|---|
| The customer opens the link before the invoice is sent | pass | `invoice.spec.ts`, and seen on screen |
| A real payment | not checked | needs real money |

"Not checked" is never a pass.
