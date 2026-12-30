# `/pasaweez:readme` design

Added in 0.5.0. It turns the way we wrote the READMEs of [Inlay](https://github.com/pasaweez/inlay) and [Secretfill](https://github.com/pasaweez/secretfill) into a skill.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| One skill for create and update | Yes | Both use the same claim check and writing check. |
| Order of the parts | One line, facts, link, picture, features, clip, known problems, run, files, license | Both READMEs have this shape. The skill leaves out a part when the project has nothing true to put there. |
| Claim check | Every claim gets "true", "false", or "not checked" | The first Inlay README said that the margin buttons "are wrong on sheets that are not 4×6". It did not say what goes wrong, and the buttons also stick on 4×6 landscape. |
| New claims | Never add one that is not checked | In our first test the skill added up to 7 known problems that nobody had made happen. |
| Clip | A GIF, from a script that stays in the project | The user asked for a clip. A committed MP4 did not play on GitHub in our test. |
| Clock | The script stops the page's clock between pictures | A live recording can drop frames on a busy computer. |
| Style and language | From the user's `CLAUDE.md` | The skill stays the same for everyone. |

## Evidence for pictures and clips

We looked at 28 READMEs of visual web apps, picked by hand or by search. 5 of them use a clip. In a set of 10 of them, 8 have a picture and 8 link the app before the first heading. So the picture and the link have more support than the clip.

## Templates, added in 0.6.0

The user asked for several templates, so that an agent can pick one for the kind of repo, and for a clip, a prompt, and a usage example, because they make a project feel alive.

| Topic | Decision | Why |
|---|---|---|
| Which kinds | 8 templates, one for each kind of repo that the author has today, plus the library half of `cli-library` | A template that nobody uses still needs updates. |
| One file for each | Yes | The agent reads one skeleton, not all of them. |
| How to pick | By what the reader comes to do, not by language or framework | A web app and an API can use the same framework and need different READMEs. |
| Clip | When something moves or changes | See the counts below. The user prefers clips, and other projects use them less. |
| Prompt | 5 lines or less, and long steps go in a file | A 100-line prompt in our dotfiles README was hard to keep up to date, and an old copy of it would be wrong. |
| Components, added in 0.8.0 | A template calls shared parts by name, such as `{{install}}`. A part that only one template needs stays in that template. | The user asked for it, like components in a frontend app. License was in 6 templates and limits in 6, so one fix needed 6 edits. |
| A build script | `build.py`, standard library only | The agent gets one skeleton with one command, and does not open up to 10 component files. A wrong name stops with an error. |
| Update of an old README | It does not move to a template unless the user asks | An update should keep the words and the order that still work. |

Two tools build a README from parts too. [andreasbm/readme](https://github.com/andreasbm/readme) has a `blueprint.md` with lines such as `{{ template:title }}`, and [readme.so](https://github.com/octokatherine/readme.so) lets people pick sections in an editor.

We counted parts in 37 READMEs that we picked by hand, on 2026-12-29. A script looked for file names and links, so the counts are rough.

- 30 have a picture. Many of these are only logos or badges.
- 3 have a GIF. 10 have a GIF, a video, or a link to one.
- 30 have a code block.

So an example has the most support. The clip and the prompt are mostly the choice of the user. We did not find a source that compares READMEs with and without a clip.

### Tests, 2026-12-29

Sonnet at medium effort, one run each.

- **Pick.** An agent read only the section "Pick a template" and looked at 16 projects of the author. It gave 15 the template we expected. It said that none fits the 16th, a GitHub profile page, and we agree. It was unsure about 3, so we added the rules under the table.
- **Write.** An agent wrote a README for a copy of [loam](https://github.com/pasaweez/loam) without its README. It picked `agent-skill`, added prompts and an example, and made no clip, because an agent session is long and could show private paths. It took 2 minutes.
- **Terminal clip.** `demo.tape` made a 2.6 second GIF of 7 KB with VHS on macOS.

Not tested: writing with the other 7 templates, and the rules we added after these runs.

### Test of the components, 2026-12-29

One run, Sonnet at medium effort. We asked for a template for repos with a website and a GitHub Action, and for the skeleton of a GitHub profile page. The agent made both with the script and opened no file in `assets/`. It found two gaps in the script: a wrong file path gave a confusing error, and an indented `{{...}}` line stayed in the output. Both are fixed.

Not tested: a full README from a skeleton that the script made.

## Product showcase, added in 0.14.0

The user asked that the first picture of every README moves, as a video or a GIF, and that a diagram or a still picture is only for when that cannot be done. The reason: people who open the repo, or the project in his [portfolio](https://github.com/pasaweez/portfolio), understand a moving picture faster.

| Topic | Decision | Why |
|---|---|---|
| Place | Above the first `##` heading, before any still picture | Before, the web app template had a still picture first and the clip lower. |
| When it cannot be recorded | An animated diagram, then a still one | An agent session takes minutes and can show private data. |
| `animate.mjs` | Draws an HTML page frame by frame | loam and this repo both need it today. |
| "Open" link, added in 0.14.1 | One bold line above the showcase, for every project that is online | The user finds that a link such as "Open Inlay" makes people want to click. Before, only the web app template had it. |
| Benefit, not features, added in 0.14.2 | The clip tells a story that ends where the user gets the result | The first clip of [Year in a Box](https://github.com/pasaweez/year-in-a-box) ended on a color theme and never showed the lock screen, which is the reason to use the app. The user pointed it out. |
| Component `clip` | Renamed to `showcase` | One name for one part. A template of your own that calls `{{clip}}` must change to `{{showcase}}`. |
| Update of an old README | Moves or makes the showcase without asking | It is the one exception to "keep the order". |

This is the user's choice. The counts above did not change: most READMEs we looked at have no clip, and we found no source that compares the two.

We used the rule on the 14 public repos of the author on 2026-12-30. 3 already opened with a GIF, 4 had a clip lower on the page, and 7 needed a new one: 4 recordings of the real thing, a chat drawn in code with the bot's real replies, and 2 animated diagrams. An old promo video of one project showed a button that the code no longer has, so the skill now says to check it.

One test, with a Sonnet subagent at medium effort on a small Python command line tool with no README: it picked `cli-library` and opened the page with an 11.6 second terminal GIF of 52 KB. It found two unclear lines about the width and the end of a terminal clip, and both are fixed. Not tested: an update of an old README, and the other 7 templates.

## Writing check, added in 0.7.0

In 0.9.0 these rules moved to their own skill, now named `slopwash`, and `readme` calls it. See [slopwash.md](slopwash.md).

The user wanted the rules inside this skill, so that it does not need other skills. An agent also cannot start `unslop`, because that skill has `disable-model-invocation: true`.

We read [humanizer](https://github.com/blader/humanizer) 5.0.2 (26 patterns), [no-ai-slop](https://github.com/petergyang/no-ai-slop), and [unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) 0.15.42 on 2026-12-29. All three have an MIT license. Many rules are in two or three of them.

| Topic | Decision | Why |
|---|---|---|
| Kept | Praise, stock words, "not X but Y", `-ing` endings, run-ups, closers, repeated headings, vague sources, bold labels, em dashes, and similar | They can all show up in a README. |
| Kept from humanizer | The list of what an edit must not change | A style edit can break a number, a limit, or a "not tested". |
| Added | History ("now supports") and a grep command | A README says how the project works today. A search finds the stock words in a second. |
| Left out | Matching a personal voice, chat and letter style, rants, biographies | A README is reference text. |
| Left out | Hyphenated pairs, repeated sentence openings, vague "associated with" | Rare in a README, or correct there. Lists of features often start the same way. |
| Changed | Em dashes: none. The others allow a few. | The author's own rule. |

### Tests, 2026-12-29

Sonnet at medium effort, one run each, before the last changes to the wording.

- **A bad README.** We wrote a 33-line README with stock AI phrases and 14 facts in it. The agent removed the phrases and kept all 14 facts. It was unsure about 4 rules, so we made them clearer.
- **A good README.** On the README of Secretfill, the agent changed nothing.

Not tested: a README in Thai, and the same task without the rules.

## Tests, 2026-12-25

Claude Code 2.1.354, Sonnet at medium effort, in new sessions. This is a small sample. The sessions did not load the user's own `CLAUDE.md` or other plugins.

### Does it start?

We stopped each of these sessions after 3 turns.

| Prompt | Expected | Result |
|---|---|---|
| "Write a new README for this project, with a clip of how to use it." | starts | 2 of 2 |
| "อัปเดต readme ให้ตรงกับ code ตอนนี้" | starts | 2 of 2 |
| "Fix the typo in README.md." | does not start | 0 of 2 started |

### Does it help?

The task was "Update the README so that it matches the project", on a copy of Inlay at `a34c7eb`.

| | Without the skill, 2 runs | First version, 2 runs | Final version, 2 runs |
|---|---|---|---|
| Found that the margin claim was wrong | 2 of 2 | 2 of 2 | 2 of 2 |
| Ran the button code on every paper to prove it | 0 of 2 reported it | 2 of 2 | 2 of 2 |
| Known problems in the new README (the old one had 3) | 8 and 6 | 7 and 10 | 3 and 3 |
| Added long sections for contributors | 2 of 2 | 0 of 2 | 0 of 2 |
| Cost for each run | $0.71 and $0.80 | $1.33 and $1.48 | $0.97 and $1.09 |

So Claude finds this wrong claim without the skill. The skill adds the proof and keeps the page short, and it costs more.

### Can it make a README from nothing?

One run, on a copy of Secretfill at `846f5af` without its README and pictures. It took 4 minutes and $0.70.

- It wrote the README, a light and dark pair, and an 11.7 second GIF of 1.1 MB. We opened all of them. The clip shows the sample, new values, and the copy.
- It filled in only `SCREEN`, `FLOW`, `prepare`, and `play` in the script, and moved the temporary files.
- It ran the build and the tests in a fresh clone.
- It reported that it could not open the live link and did not run a writing check.

In an earlier run the session had no permission to read `showcase.md`. It wrote the text and said that the pictures and the clip were missing.

### The script

`assets/record.mjs` made light and dark pictures and a GIF of the Secretfill page with two taps. On a small test page it dragged a slider and moved a CSS animation.

### Not tested

- The commands and the live link in the update runs. Those sessions could not install packages or open the network.
- The writing checks from a user's `CLAUDE.md`.
- The final wording of the writing check and the Playwright install step in the update runs. We changed both after those runs.
- The way to record video, WebGL, and apps that wait for a server.
- Other models.
