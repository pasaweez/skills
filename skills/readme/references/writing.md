# Writing check for a README

A README is reference text. The reader wants to know what the project does and how to use it. Fix what gets in the way of that, and leave a good sentence alone.

## Do not change

These win over every rule below.

- Commands, code, paths, option names, link targets, and quotes.
- Numbers, versions, dates, names, and limits.
- How sure a claim is. "Should work on Linux, not tested" must not become "works on Linux".
- A warning, a condition, or a step that the reader needs.
- A joke or a slogan that the user wrote or asked to keep. Praise with no fact in it, such as "The ultimate tool", is not a slogan to keep.

A sales promise, such as "never lose a receipt again", is not a fact. You may cut it.

## Say it plainly

| Look for | Do this |
|---|---|
| A sentence that could be in the README of another project | Give the number, the name, or what happens. If you have none, cut it. |
| Praise: powerful, seamless, simple, easy, robust, modern, elegant, blazing fast, cutting-edge, comprehensive | Cut it, or give the fact behind it. "Fast" becomes "converts 1,000 rows in 2 seconds", if you measured that. |
| Long words: leverage, utilize, facilitate, enable, streamline, delve, crucial, in order to | Use the short word: use, help, let, important, to. |
| "Serves as", "acts as", "boasts", "features" | Use "is" or "has". |
| Two names for one thing, such as app, tool, and platform for the same project | Pick one name and repeat it. |
| "Not just X, but Y", or "No X. No Y. Just Z." | Say Y. Keep a "no" that answers a real question, such as "It needs no account". |
| An ending like ", ensuring reliability" or ", making it easy to scale" | Cut it, or write the result as its own sentence with a fact. |
| No actor: "the file is parsed" | Say who does it: "Inlay reads the file". Keep the passive when nobody needs to know who. |
| A sentence that you must read twice | Make two sentences. One idea in each. |
| Text cut too short: arrows, missing verbs, "Bad date → exit 2" | Write the whole sentence. Tables, labels, and option lists can stay short. |
| "Could potentially", "might possibly" | Use one "may". Keep the doubt if it is real. |
| "Widely used", "studies show", "industry standard" | Name the source and link it, or cut it. |

## Get to the point

| Look for | Do this |
|---|---|
| A run-up: "Welcome to", "In today's world", "Let's dive in", "Here's the thing" | Start with the sentence after it. |
| A first sentence that repeats the heading | Cut it. |
| Text about the page: "This section describes how to install" | Give the install command. A short line that says what a picture or a clip shows can stay. |
| History: "now supports", "was rewritten", "previously" | Say how it works today. Cut the history, also when it names a version, unless the reader must act on it, such as a rename that breaks an old install. |
| An argument with nobody: "You might think", "Don't get me wrong" | Cut it. Keep a choice that the reader must make. |
| Three things because three sounds complete | Keep the true ones. |
| A last line that sums up or sells: "That's it!", "Happy coding!", "Ultimately" | Stop at the last fact or the next step. |
| Chat left in the text: "Certainly!", "I hope this helps", "Let me know" | Cut it. |

## Format

| Look for | Do this |
|---|---|
| Emoji or Title Case in a heading | Use sentence case. Standard headings such as "Install" and "Limits" are fine. |
| A fact under the wrong heading | Move it. |
| A bold label that the line repeats: "**Fast:** It is fast" | Write one sentence. A bold name followed by new facts is fine. |
| Bold on many words | Keep it for a warning or for a word that people scan for. |
| Bullets that explain one idea together | Write a paragraph. Use bullets for separate items and numbers for steps. |
| Em dashes, or a hyphen used as one | Use a period, a comma, or "because". Keep ranges such as 4–8. |
| A colon before a reveal: "The best part: it learns" | Write one plain sentence. Use a colon before a list, code, or an example. |
| Curly quotes in new text | Use straight quotes. |

## How to check

1. Read the whole page once before you change a word.
2. Find the places that a search can find. Run this from the root of the project. A match is a place to look, not always a mistake, and code blocks match too.

   ```sh
   grep -nEi '—|[“”‘’]|→|powerful|seamless|robust|effortless|blazing|cutting-edge|comprehensive|leverag|utiliz|facilitat|streamlin|delve|crucial|in order to|serves as|not just|not only|dive in|welcome to|this section|now supports|previously|happy coding|, (ensuring|making|allowing|enabling|providing) ' README.md
   ```

3. Read the page again for what a search cannot find: empty sentences, two names for one thing, missing actors, and endings that only sum up.
4. Compare the new page with the old one. Every fact about how the project works today, every limit, and every command must still be there, with the same strength.

For a README in another language, use the same rules for meaning and format. Skip the English words.

## Sources

The rules are chosen from three skills with an MIT license, written again for READMEs: [humanizer](https://github.com/blader/humanizer) by blader, [no-ai-slop](https://github.com/petergyang/no-ai-slop) by Peter Yang, and [unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) by Lauren Tan. "History" and the grep command are ours.
