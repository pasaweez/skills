# English

Use these with the shared rules in `SKILL.md`.

| Look for | Do this |
|---|---|
| Praise: powerful, seamless, simple, easy, robust, modern, elegant, blazing fast, cutting-edge, comprehensive | Cut it, or give the fact behind it. "Fast" becomes "converts 1,000 rows in 2 seconds", if someone measured that. |
| Long words: leverage, utilize, facilitate, enable, streamline, delve, crucial, in order to | Use the short word: use, help, let, important, to. |
| "Serves as", "acts as", "boasts", "features" | Use "is" or "has". |
| "Not just X, but Y", or "No X. No Y. Just Z." | Say Y. |
| An ending like ", ensuring reliability" or ", making it easy to scale" | Cut it, or write the result as its own sentence with a fact. |
| No actor: "the file is parsed" | Say who does it: "Inlay reads the file". Keep the passive when nobody needs to know who, or when the text does not say. |
| "Could potentially", "might possibly" | Use one "may". |
| "Welcome to", "In today's world", "Let's dive in", "Here's the thing" | Start with the sentence after it. |
| "You might think", "Don't get me wrong" | Cut it. Keep a choice that the reader must make. |
| "That's it!", "Happy coding!", "Ultimately" | Stop at the last fact. |
| Title Case in a heading | Use sentence case. |
| Curly quotes in new text | Use straight quotes. |

At A1 and A2, also change these:

| Look for | Do this |
|---|---|
| A phrasal verb or an idiom that a learner may not know: carry out, get rid of, out of the box | Use one common verb: do, remove. For "out of the box", say what works after the install. |
| A noun made from a verb: "perform the installation of" | Use the verb: "install". |
| "Which", "whose", or "having done" inside a sentence | Make a second sentence. |
| "Should you need", "were it to fail" | Use "if". |

## Search

This finds the stock phrases in a file. A match is a place to look, not always a mistake, and code blocks match too.

```sh
grep -nEi '—|[“”‘’]|→|powerful|seamless|robust|effortless|blazing|cutting-edge|comprehensive|leverag|utiliz|facilitat|streamlin|delve|crucial|in order to|serves as|not just|not only|dive in|welcome to|this section|happy coding|, (ensuring|making|allowing|enabling|providing) ' <file>
```
