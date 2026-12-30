---
name: readme
description: Write or update the README of a project from a template for its kind of repo, with a moving product showcase at the top, a usage example, and a prompt to copy, and check every claim against the code.
when_to_use: The user asks to write, create, rewrite, improve, or update a README, to pick a README template, to add a screenshot, clip, GIF, example, or prompt to it, or to check that it still matches the project after a change or release ("เขียน readme", "อัปเดต readme"). Skip it for a typo or a one-line fix, and for other docs such as architecture or API pages.
---

# README

A good README lets a stranger see what the project does, try it, and trust what it says. Follow the user's `CLAUDE.md` for language, style, and git.

## Pick the job

- No README, only a stub, or the user asks for a rewrite: **create**.
- A README that works but may be old: **update**.

## Create

1. Read the code, the package files, the CI, and the license. Run the project. Do not write from the old README or the spec, because both can be wrong.
2. Write down the facts: what it does, for whom, the live link, how to run it, and what does not work.
3. Pick one template and build its skeleton. Fill it in. Leave out a part when there is nothing true to put in it, and remove every `<placeholder>` and `<!-- note -->`.
4. Make the product showcase and show the project in use, as described below. Open [references/showcase.md](references/showcase.md) when you make a picture or a clip, not before.
5. Do the claim check, then the writing check.

### Pick a template

Ask what the reader comes to do.

| The reader wants to | Template |
|---|---|
| Open it in a browser and use it | `web-app` |
| Run it in a terminal, or import it | `cli-library` |
| Install it into a coding agent: a skill, plugin, or MCP server | `agent-skill` |
| Copy it to start their own project | `starter` |
| Set up a machine: dotfiles, editor or server settings | `settings` |
| Send it a request or a message: an API, bot, or GitHub Action | `service` |
| Flash it to a board, or build the hardware | `device` |
| Learn the answer to one question: a spike or benchmark | `experiment` |

- When two fit, use the one that a reader can do with the least setup, such as a live site before a GitHub Action. Take a part from the other one if you need it.
- An app that is not online yet keeps its template. Say its status in the first lines, and leave out the link.
- A project that is only a spike so far is an experiment, until people can install it.
- When none fits, combine components yourself, as described below.

### Build the skeleton

A template is a list of components, like a page in a frontend app. A component is one part of a README, such as `install` or `showcase`. The script puts them together:

```sh
python3 <skill dir>/scripts/build.py web-app
```

Read its output, not the files in `assets/`. A note above each part says when to use the part and what goes in it. Name a heading after the task when that is clearer, such as "Fill a `.env` file" instead of "What it does".

**When no template fits,** pick the components yourself, in the order that a reader needs them. `build.py --list` shows all of them. Change the headings in the output.

```sh
python3 <skill dir>/scripts/build.py title showcase install example limits license
```

**When the user wants a template for more than one repo,** write a Markdown file with lines such as `{{install heading="Put it on the device" note="Build and flash."}}` and give its path to the script. `title`, `showcase`, `picture`, and `diagram` have no heading, so they take only a `note`. Write a part as plain Markdown when only that template needs it. If the user owns this skill's repo, a new template goes in `assets/templates/`, and a part that a second template needs moves to `assets/components/`.

### Open with the product showcase

The first picture of a README is the **product showcase**, and it moves. A visitor then sees what the project does before they read. Put it above the first `##` heading, after the name, the one line, and the link to the app. Take the first of these that you can make:

1. **A GIF of the real thing**: the app, the terminal, or the device, from start to result.
2. **An animated diagram**, when the real thing takes minutes, costs money, or shows private data. Say under it that it is a diagram, not a recording.
3. **A still diagram or picture**, only when you tried 1 and 2 and both failed. Give the reason in your report.

"The page stands still" is not a reason: use the app, and record that. A logo, a badge, or a banner is not a showcase. Do not put a still picture above it.

**Tell what the project does for the user, not what its settings can do.** The clip is a short story: the user has a need, does the main step, and gets the result in the place where they use it, such as the lock screen, the printed page, or the chat. Changing a color or a layout is a feature. Leave it out, or put it lower on the page. If the result comes with time, let the time pass in the clip. Before you record, write one sentence: "After this clip, the visitor knows that they can ___." When it names a setting, pick another story.

The showcase must be true today. Check an old promo video or mockup against the code before you use it.

When people can open the project at a public address, in any template, put one bold link on its own line just above the showcase, and link the showcase to the same address: `**[Open <Name>](<live link>)**`. Name the project, not the address. Open the link first to check that it works. Leave it out when nothing is online.

### Show it in use

A reader should see the project work before they install it. Use each of these that fits:

- **Picture.** Add a still one below the showcase when it shows something new, such as the app on a computer after a clip on a phone.
- **Example.** Give one real input and its real output. Copy the output from a run you did. If you cut it, say so. When the tool writes to the user's own data, run it on sample data in an empty folder or a test config.
- **Prompt.** Add one when the reader can give the work to an agent: install it, set it up, start a project with it, or use it. Skip it when a click does the job.

Rules for a prompt:

- Put it in its own `text` block, so that GitHub shows a copy button.
- Keep it to 5 lines or less. Put long steps in a file in the repo, and let the prompt tell the agent to read that file. Then a change to the steps does not change the prompt.
- Say where the agent must stop and ask a person. Never put a secret in it.
- Test it in a new session. If you cannot, run each command in it and report the prompt as not checked.

## Update

1. Find the last change to the README: `git log -1 --format=%h -- README.md`. Read what changed in the project since then: `git log --stat <hash>..HEAD`.
2. Do the claim check on the whole README, not only on the parts that changed. A claim can be wrong from its first day.
3. Add only what changes whether or how a visitor uses the project. A README is not a list of every feature, bug, and document. Remove what is gone. A fixed bug leaves "Known problems".
4. Keep the words that are still right. Do not rewrite the page, change its order, or move it to a template unless the user asks. If it has no example or prompt and one would fit, offer it in the report.
5. The product showcase and its "Open" link are the exception to step 4. If the first picture does not move, move a clip that is lower on the page to the top, or make one. Add the "Open" link too when the project is online.
6. Look at each picture and the clip next to the running app. Make them again only when the look or the flow changed, with the project's own script if it has one. Then fix the alt text.
7. Do the writing check on the lines you changed.

If nothing is wrong or missing, and the showcase moves, say so and change nothing.

## Claim check

List every claim: features, numbers, sizes, names, limits, privacy, known problems, commands, paths, and links. For each one, find the proof.

- **Feature, number, or limit:** read the code that does it, or use the app. A label in the interface is not proof.
- **Known problem:** make it happen again. Write exactly when it happens. "Wrong on other sheets" is too wide if only the large sheets fail.
- **Privacy or safety:** read every place that sends or stores data. Say what stops it, and what is not covered.
- **Command:** run it in a fresh clone.
- **Path or link:** open it.

Each claim gets one result: **true**, **false**, or **not checked**. Fix or cut a false claim. If you could not check a claim that was already there, keep it and tell the user. "Not checked" is never "true".

Never add a claim you did not check. A bug you found only by reading code, or a license you know from memory, goes in your report and not in the README.

If the code is wrong and the README is right, do not hide it in the README. Tell the user.

## Writing check

Start the `pasaweez:slopwash` skill on the README. If you cannot start it, read [../slopwash/SKILL.md](../slopwash/SKILL.md) and follow it. Give it the file, the job (after an **update**, only the lines you changed), the level and limits that the user or the project set, and the rules below. With no level, it uses its default.

- Cut history, such as "now supports" or "was rewritten". Say how the project works today. Keep it only when the reader must act on it, such as a rename that breaks an old install.
- Use a badge only when a reader acts on it.
- The alt text says what the picture shows, and for a clip, each step.
- Write no private paths, names, keys, or customer data, in the text or in the pictures.
- If the user's `CLAUDE.md` asks for one more writing check, run it too. If you cannot start it, report it as not run.

## Doubt your work first

Read the page once as a person who sees the project for the first time. Can they tell what it is, and can they start it? What is wrong, missing, or not needed? Check the answer against the code or the page, fix it, and look at that part once more.

## Finish

Look at the page as GitHub shows it, on the branch, in light and dark. If you may not push, report this as not checked. Then report:

- what you changed and why
- each false claim you found, with its proof
- what you did not check, and each writing check you did not run
- problems in the code that you found on the way
