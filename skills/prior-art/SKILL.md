---
name: prior-art
description: Find prior art and evidence before you design or build a UI, feature, screen, flow, data model, schema, process, or document format. Also use when you research sources, docs, or best practices.
when_to_use: The user asks to design, plan, or build something, add a feature, write a spec, make a schema, compare options, pick a library, or research a topic ("best practice", "how do others do it", "find sources"). Skip it for a one-line fix.
---

# Prior art

## First: do we need it?

1. Name the problem it solves today, and for whom. If the answer is "later", stop and tell the user.
2. Look at similar projects of the same kind. Count how many have it and how many do not. Say how you looked and what you could miss.
3. Count the cost: lines, CI time, and things to keep working.
4. Do this also for an item in an accepted spec, just before you build it.
5. Report: need now, need later (and what would make it needed), or do not need.

## Before you design or build

1. Find what the user already decided: the decision log, the specs, or the knowledge base that `CLAUDE.md` names. Follow it, or say why it no longer fits.
2. Find 3 or more mature sources: official docs, specs, RFCs, design systems (Material, Apple HIG, GOV.UK, Atlassian, Polaris), or well-known products.
3. Find 1 or more sources close to the project: its country, law, platform, and scale. For Thai users, look at Thai banks, Thai government sites, LINE, and PDPA.
4. Find failures: post-mortems, incidents, removed features, and why they failed.
5. Date each source. Check that it is still current.
6. For UI, take screenshots into a folder that git ignores, such as `scratch/`.
7. Write the shared pattern and the differences. Design from it. If you do something different, say why.
8. Take the pattern, not the work. Copy code, text, or images only when the license allows it, and credit it.

## Doubt your work first

Before you report or build, ask what would show that your pick is wrong, and look for it. Do the sources say what you wrote? Do they fit this project? Is there a simpler way? If the answer changes the pick, change it and check once more. Report what is still open.

## Agree before you build

When the work adds or changes structure, such as a feature, service, data model, or process, end with these two parts. Skip them for research only and for a small fix.

1. **Concept**, one page at most: the problem and who has it, the idea, how the system does it today, where this differs and why, which source supports it, and what is left out.
2. **Structure**: the parts, the data, the interfaces between them, where the files go, and how to undo it.

Send both with your pick for each open question, then stop. Build after the user agrees. If the user already said to finish without them, write both down and go on, but still wait before a step that is hard to undo. A subagent returns both to its caller and does not wait.

## How to research

- Use the cheapest model: haiku fetches, sonnet sums up, opus judges.
- Source order: official docs and specs, then papers, then vendor blogs, then other blogs.
- For a paper, give the arXiv ID or DOI, the date, and the numbers from the abstract. For AI topics, prefer the last 2 years.
- Copy quotes exactly, with the section. When a decision rests on a quote, fetch it yourself.
- Save each source where the project keeps them, or in the knowledge base that `CLAUDE.md` names: name, URL or path, fetch date, exact quotes, and what you used it for. Never save personal data.
