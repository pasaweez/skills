# Questions

Read this at step 2. Skip it when you know the result, the users, how to check it, and the limits. Then write down what you assumed.

## What to ask

- At most 5, and only what would change what you build or test. For the rest, use your pick and mark it as a guess.
- First the one whose answer changes the others. When one depends on another, write "if yes to 1, then".
- Each one has the reason it matters and your pick, so that the user can answer "yes to all".
- The work has 2 or more parts that can ship alone: ask which ones go in this release.
- A wide word, such as "fast": ask for an example or a number.
- Ask early about the release: may you release alone when a written list of checks passes? Without a clear yes, the release stays a stop.

## The message

1. What you understood: the result, the users, why now, how we see that it works, the limits, and what you will not do.
2. The rules: "When [event], the system must [result]" and "If [bad case], the system must [result]". Think of empty, twice, late, in the wrong order, no permission, and another system that is down. Mark the guesses.
3. The questions with your picks.
4. What you go on with now.
