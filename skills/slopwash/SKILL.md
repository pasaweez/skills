---
name: slopwash
description: Remove AI slop from a text in Thai or English and make it easy to read, at a language level the user sets, without changing its facts. The default level is A1-A2 plus technical terms.
when_to_use: The user asks to simplify a text, make it easy to read, check its writing, remove AI slop or AI-sounding phrases, or set a language level or writing limits for it ("ตรวจภาษา", "เขียนให้อ่านง่าย", "ปรับเป็น A2", "ให้ไม่เหมือน AI เขียน", "ลบ ai slop"). Also when another skill asks for a writing check. Skip it for a typo, a translation with no level, code, and normal chat replies.
---

# Slopwash

Wash the AI slop out of a text, and make it easy to read for the people it is for. Keep every fact.

## Settings

Take these from the user's words. Ask nothing when a default fits, and say in the report which level you used.

| Setting | Default | Examples |
|---|---|---|
| Job | Edit the text | "only check it", "write it from these notes" |
| Language | The language of the text. Thai with many English terms is Thai. | "in English" |
| Level | A1-A2 plus technical terms | "B1", "for a lawyer", "for a child of 10" |
| Requirements | None | "at most 200 words", "formal", "do not use the word X", "keep the headings", a word list |

"Only check" means: list each problem with its line and a fix, and change nothing.

When two rules disagree, the higher one wins:

1. Facts, as listed in "Do not change".
2. What the user asked for now.
3. The rules of the project, such as its `CLAUDE.md`, style guide, or word list, and the rules of the skill that called this one.
4. The level.
5. The rules in the language file.

If a requirement cannot be met without losing a fact, keep the fact and tell the user.

## Do not change

- Commands, code, paths, option names, link targets, and quotes.
- Numbers, versions, dates, names, and limits.
- How sure a claim is. "Should work on Linux, not tested" must not become "works on Linux".
- A warning, a condition, or a step that the reader needs.
- Who said or did something. If the text does not say who, do not guess.
- A joke or a slogan that the user wrote or asked to keep. Praise with no fact in it, such as "The ultimate tool", is not one. A sales promise, such as "never lose a receipt again", is not a fact. You may cut both.

## Levels

CEFR levels describe what a person can do, not a text. This table is our own reading of them, as limits for a text. For Thai the levels are only a rough guide, because we found no official CEFR word list for Thai.

| Level | Words | Sentences |
|---|---|---|
| A1 | The most common everyday words | One idea. English: about 10 words. No clause inside a clause. |
| A2 | Everyday words, and common words of the reader's work | One idea, with a simple link such as "and", "but", "because", "when", "if". English: about 15 words. |
| B1 | Normal words for a topic the reader knows | Up to two linked ideas. English: about 20 words. |
| B2 | Exact words, also abstract ones | Longer sentences are fine if one reading is enough. English: about 25 words. |
| C1-C2 | Any word that is the right one | Any length that stays clear. Still no filler. |

- **A1-A2, the default:** use A1 words and sentences first. Use A2 when A1 would lose the meaning or sound like a list of commands.
- The word counts are for English. Thai has no spaces between words, so count ideas there, not words.
- A sentence above the level needs a change, even when it is well written. A sentence at the level that breaks no rule stays as it is.
- For a group of readers with no level, such as "for a lawyer", pick the level, and say which one.

**Technical terms** stay at every level. A technical term is a name, a command, or a standard word that the reader would search for, such as `commit`, idempotent, or OAuth. Do not replace it with an easy word that means something else. If the reader may not know it, explain it once in a few words. A long word that is not a term, such as "utilize", is not protected.

## Steps

1. Read the whole text once. Note who reads it and what they need from it.
2. Write a list of its facts, conditions, limits, and "not sure" claims. You need it in step 5.
3. Open the file for the language, and only that one: [references/en.md](references/en.md) or [references/th.md](references/th.md). For another language, use the shared rules below and the level.
4. Edit the text with the shared rules, the language file, and the level.
5. Compare the new text with your list. Every item must still be there, with the same strength.
6. Read the new text once more as the reader. Fix a place that you must read twice or that sounds like a machine.
7. Doubt your own edits: is each one better than the old line, or only different? Put the old line back when you cannot say why the new one is better.

Edit a file in place. For text in the chat, give the new text first. Then report in a few lines: the level, what you changed, and each place where a fact or a requirement stopped you. If nothing needed a change, say so.

To write a new text, use the same rules. Use only facts you were given or checked. Mark a gap, and do not fill it.

## Shared rules

**Say it plainly**

- Cut a sentence that could be in a text about any other thing, or put the number, the name, or what happens in it.
- Use one name for one thing, and repeat it.
- Say who does what.
- Say what it is. Do not first say what it is not. Keep a "no" that answers a real question, such as "It needs no account".
- Write whole sentences. Use no arrows and no missing verbs. Tables, labels, and option lists can stay short.
- Use one "may", not two. Keep the doubt if it is real.
- Name the source of "studies show" or "widely used", or cut it.

**Get to the point**

- Start with the point. Cut a welcome, a run-up, and a first sentence that repeats the heading.
- Cut text about the text, such as "This section describes".
- Do not write three things because three sounds complete. Keep the true ones.
- Stop at the last fact or the next step. Cut a last line that sums up, sells, or cheers.
- Cut chat that was left in, such as "Certainly!" or "I hope this helps".

**Format**

- Use no emoji and no em dashes, unless the user asked for them. Keep ranges such as 4–8.
- Put a fact under the heading where the reader looks for it.
- Bold a warning or a word that people scan for. Do not repeat the bold label in the line after it.
- Use bullets for separate items, numbers for steps, and a paragraph for one idea that needs explaining.
- Use a colon before a list, code, or an example, not before a reveal.
