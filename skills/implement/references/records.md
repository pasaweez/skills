# Records

Read this for Full and Strict work, and when you go on with old work.

The repo has its own place for specs, tasks, or logs: use that. If not:

| File | Holds | Git |
|---|---|---|
| `specs/<feature>/spec.md` | The rules, what is hard to undo, the slices, open questions, and each approval with its date and commit | Yes |
| `specs/<feature>/decisions.md` | What you chose for the user | Yes |
| `scratch/<feature>/state.md` | Where the work is now | No. Check with `git check-ignore`. If needed, add `scratch/` to `.git/info/exclude` |

Never write a secret or personal data in them. Do not write line by line plans, run logs, or raw research.

## state.md

Write it after each slice, after each answer of the user, and before a long command or a handoff. A compaction comes with no warning. Keep it under 40 lines and write over the old text.

```text
Orders of the user that still hold: "<exact words>"
Approved: <step, date, commit>    Not approved: <list>
Where: step, slice, branch, last commit, result of the checks
Next: <one action>
Waiting for the user: <question, and the pick you go on with>
Tried and failed: <what, and why>
```

Lost it? Build it again from the spec, `decisions.md`, and git.

## decisions.md

Add a row **before** you act, when the user might choose another way: what people see, data, security, cost, a dependency, a skipped check, or an unclear rule. Not for names in the code. A step that cannot be undone is a question, not a row.

| # | Decision | Because | Option not taken | To change it | User |
|---|---|---|---|---|---|
| 1 | Late books are red and on top | Staff must call these people first | Sort by name | Easy, one file | |

The user writes `ok` or `fix` in the last column. Only the main agent writes here, and subagents report to it. At the end, compare the file with the diff and add what is missing. After the release is done, or the user ends the work, delete the files that you made in `scratch/<feature>/`. Keep files that you did not make.
