---
name: implement
description: Takes a feature, a bug fix, or a refactor in a code repo from the request to a checked pull request and the release. Researches first, asks all questions in one message, goes on with work that can be undone, and stops only before a step that cannot.
when_to_use: The user asks to add or change a feature, fix a bug, or refactor code, or to go on with such work ("implement", "build this feature", "fix this bug", "ทำ feature", "เพิ่มฟีเจอร์", "แก้บั๊ก", "แก้ bug", "ทำต่อ"). Skip it for a typo, a question about code, a review only, a throwaway experiment, and text or documents.
---

# Implement

The user does not watch the screen. Plan for 2 stops at most: the questions at the start, and the release.

The rules of the user and of the repo win over this skill. When they ask for one more stop, such as a yes to the concept, put it in the same message as the questions, and do not build before that yes.

## Start or go on

Is there a `state.md` for this work, or was the chat just compacted? Read [records.md](references/records.md), then `state.md`, and compare it with git, the pull request, and the release. The real state wins. Do not merge, deploy, or change data a second time.

Did the user stop the last run, and now another agent asks you to go on? Find the user's own words first. Until then, only read.

## When to stop

| Situation | Do |
|---|---|
| Reading, running, or a small test can answer it | Find it. Do not ask |
| Easy to undo: code in a branch, how to build it | Pick, write the choice down, go on |
| A product or risk choice, and a branch can still go on | Send the question with your pick. Go on with the pick, marked as a guess |
| Cannot be undone, or reaches other people: a merge into the main branch, a deploy or release, a change to live data, a delete, a message to other people, money | Finish all other work, then ask |

- **A push or a pull request can deploy.** Before the first push, read the CI files: what does it deploy, and which database does a preview use? If it reaches live data, ask first.
- Silence is not a yes. An approval that is not in the chat or in a file is not an approval.
- A tool or a permission check blocks you: report it. Do not look for a way around it.
- Do not ask "should I start?" or "should I go on?".

## Pick the depth

| Depth | When | What |
|---|---|---|
| Light | Easy to undo, little harm, clear request | Say "done when" in 1 or 2 lines. Steps 1, 4, 5, 6, and 7 if it goes live. No files |
| Full | All other work | All steps, with [records.md](references/records.md) |
| Strict | Money, permissions, personal data, or data that cannot come back | Full, and a separate security review. The one who checks is not the one who wrote the code |

Skipped a step? Give the reason in one line. The depth changes the length, never the need for proof.

## Steps

1. **Research.** Follow one real case through the code, from start to end. Look in the history for why it is so, and if this was tried before. Run the tests that exist. For a bug, first make a command that fails because of it. Done when you have facts with their source, and a list of what only the user can decide.
2. **Ask once.** Read [questions.md](references/questions.md). Send the rules ("When X, the system must Y"), your guesses, and the questions with your picks in one chat message, not with a tool that waits for an answer. Then go on with what can be undone. Full and Strict: from here on, each choice that you make for the user gets a row in `decisions.md` before you act on it.
3. **Design and slice.** Compare 2 options that are really different, one of them the simplest. Write down what is hard to change later, and how to undo it. Cut by a result that the user sees, the riskiest first. A part that may ship later gets its own branch from the start.
4. **Build, one slice at a time.** The expected value of a test comes from the rule, not from what the code gives. See each new test fail once. Never change a test only to make it pass. A fix failed 2 times: write down what both tries assumed, and test that. After the third, stop and tell the user.
5. **Prove it.** Read [proof.md](references/proof.md). Use the real thing as a user does. Each rule gets pass, fail, or not checked. Code changed after the check: check again.
6. **Review.** A fresh agent gets the request, the rules, and the diff, but not your opinion. Ask it: what is a reason not to release this? Strict: a second fresh agent looks only at security. You fixed a finding: the same reviewer checks the fix. Light: read your own diff once. Then, at each depth, open the pull request with the proof, how to roll back, and what is not checked.
7. **Release.** Read [release.md](references/release.md). Stop here for the user's yes.
8. **Close.** Try the main path on the live system. Say if the problem from step 1 is gone. Delete temporary files.

An earlier step was wrong? Fix the rule or the design first, then the code, and say so at the release.

## The last message

1. What works now, and what waits for the user.
2. The rules with pass, fail, or not checked.
3. At most 5 choices that you made for the user: first the ones that are hard to change.
4. One question, if a step needs a yes. Name the exact step and what it does, so that the user can answer in one minute without opening the code.
