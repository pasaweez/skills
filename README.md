# pasaweez/skills

Claude Code skills for software engineers. They work in Thai and English. `debrief` is Thai-first, with Buddhist-era dates, Thai fonts, and Thai document rules built in.

<p align="center">
  <img src="docs/showcase/skills.gif" width="800" alt="Three skills. slopwash: a text full of stock phrases, the phrases are crossed out, and a short text with the same facts appears. readme: the files of a project are read, and a README with a moving picture appears. debrief: a meeting recording becomes text with two speakers, then an article with open questions and action items.">
</p>

This is an animated diagram, not a recording. The two `slopwash` texts are from a real run.

| Skill | What it does |
|---|---|
| `/pasaweez:debrief` | Turns a meeting recording, notes, photos or an Excalidraw board into a speaker-separated transcript and an essay-style article with pictures and diagrams that ends with open questions and action items (PDF). On request it also writes a bullet summary and ISO/IEC 29110 meeting minutes (รายงานการประชุม) as PDF and .docx. |
| `/pasaweez:agent-patterns` | Picks how many agents a task needs and how they work together: one agent, a verifier, lanes, best of N, a council, or reviewers. Claude reads only the steps of the pattern it picks. |
| `/pasaweez:write-prompt` | Checks what an agent writes for an agent to follow: a prompt for a subagent, a skill, a custom agent, or `CLAUDE.md`. In our test the text that loads in a skill or agent was less than half the size, with about 13 rules that the user never gave in place of about 65, and the work was the same. It did not show fewer failed tasks. Named `clear-orders` in 0.15.0. |
| `/pasaweez:ship-change` | Takes a feature, a bug fix, or a refactor from the request to a checked pull request and the release. It researches first, asks all its questions in one message, and goes on with work that can be undone. It stops before a merge that deploys, a release, or a change to live data. |
| `/pasaweez:prior-art` | Before you design or build: checks that you need it, then finds mature sources, local sources, and failures. Ends with a concept and a structure that you agree to before the build. Also sets the rules for research and quotes. |
| `/pasaweez:readme` | Writes or updates a project's README. It picks one of 8 templates for the kind of repo, checks every claim against the code, opens with a moving product showcase, and adds a real example and a prompt to copy. |
| `/pasaweez:slopwash` | Removes AI slop from a text in Thai or English, makes it easy to read, and keeps its facts. You can set the language level and other limits. The default is CEFR A1-A2 plus technical terms. |
| `/pasaweez:token-audit` | Shows where your Claude Code tokens go, from the logs on your computer. Then it helps you test one change at a time, and keep it only if the results are still right. |

## Install

```text
/plugin marketplace add pasaweez/skills
/plugin install pasaweez@pasaweez
```

Before 0.4.0 the plugin was named `pasaweez-skills`. If you installed that name, first run `/plugin uninstall pasaweez-skills@pasaweez` and `/plugin marketplace update pasaweez`.

### What `/pasaweez:debrief` needs

Run `bash <plugin dir>/skills/debrief/scripts/doctor.sh`. It checks for each of these and prints the install command for anything missing.

- `ffmpeg`, `pandoc`, `uv`, `python3`, `whisper-cpp` (`brew install ffmpeg pandoc uv whisper-cpp`)
- the whisper `ggml-large-v3.bin` model and the `ggml-silero-v5.1.2.bin` VAD model in `~/.cache/whisper.cpp/`
- Google Chrome, or Playwright's `chromium-headless-shell`, for PDF export
- **Optional, for recordings without captions:** a Hugging Face token (`hf auth login`) with the [pyannote/speaker-diarization-3.1](https://huggingface.co/pyannote/speaker-diarization-3.1) terms accepted
- **Optional:** the `diagram-design` skill for nicer redrawn flows. Without it, diagrams are drawn in Mermaid.

Tested on macOS with Apple Silicon. Linux should work but is untested. Recordings never leave your machine.

### What `/pasaweez:readme` needs

Pictures and clips of a web page need Node.js, `ffmpeg`, and Playwright. So does an animated diagram. A terminal clip needs [VHS](https://github.com/charmbracelet/vhs). The text needs none of them. It checks the text with `/pasaweez:slopwash`, which is in the same plugin.

It has 8 [templates](skills/readme/assets/templates): web app, CLI or library, agent skill, starter, settings, service, device, and experiment. A template is a list of [components](skills/readme/assets/components), such as `install`, `showcase`, and `prompt`. To make your own template, put the components you want in a Markdown file:

```text
{{title}}

{{showcase note="Show the first run."}}

{{install heading="Put it on the device"}}

{{license}}
```

`python3 skills/readme/scripts/build.py <your file>` prints the skeleton, and `--list` shows every component. The script needs Python 3 and no packages.

### Use `/pasaweez:slopwash`

Say what you want in your own words, in Thai or English:

```text
/pasaweez:slopwash docs/guide.md
/pasaweez:slopwash docs/guide.md at B1, at most 200 words, do not use the word "platform"
/pasaweez:slopwash ตรวจ docs/คู่มือ.md อย่างเดียว ไม่ต้องแก้
```

With no level, it uses A1-A2 and keeps technical terms such as `commit` and OAuth. The levels are our own reading of CEFR, and for Thai they are only a rough guide.

### Use `/pasaweez:token-audit`

```text
/pasaweez:token-audit
/pasaweez:token-audit last 30 days, only my-app
/pasaweez:token-audit ทำไมอาทิตย์นี้ใช้ token เยอะ
```

You can also run only the script. It needs Python 3 and no packages, sends nothing, and changes nothing:

```sh
python3 skills/token-audit/scripts/audit.py --days 7
```

It counts in USD at API list prices, so that cheap and expensive tokens can be compared. This is not your bill. The output has the names of your project folders, but no text from your chats. It is tested on macOS only.

## How `/pasaweez:debrief` works

```
/pasaweez:debrief path/to/recording.mp4
```

1. Copies the inputs into `<output_dir>/<DDMMYYYYNN> <topic>/record/`.
2. Transcribes the audio locally with whisper.cpp large-v3.
3. Identifies speakers from the meeting captions, or with pyannote when there are none.
4. Corrects the transcript with parallel subagents, using your project's people list and glossary.
5. **Stops once** and asks you, one question at a time, who the speakers are, how names are spelled and what the topic is. Unclear words come as one table you can accept in a single reply.
6. Writes `_article.md`. A separate verifier subagent checks every sentence against the transcript, round after round, until it finds nothing.
7. Exports the article to PDF. Add `outputs: article, summary, minutes` in `.debrief/debrief.md` to also get the bullet summary and the minutes (PDF and .docx).

Settings for each project live in `.debrief/` at the project root: `debrief.md`, `people.md`, `glossary.md` and optional `templates/`. They are created on the first run. Re-running on a meeting folder resumes from where it stopped.

## Credits

- `/pasaweez:slopwash` uses rules from [humanizer](https://github.com/blader/humanizer), [no-ai-slop](https://github.com/petergyang/no-ai-slop), and [unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) (all MIT). Its sentence limits draw on [ASD-STE100](https://www.asd-ste100.org/) and [GOV.UK](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/).
- The checkpoint questions follow the approach of [Matt Pocock's grilling skill](https://github.com/mattpocock/skills) (MIT).
- Minutes content follows ISO/IEC 29110-5-1-2 (Meeting Record).
- The article ends with action items that each have an owner and a due date, as in [Atlassian's meeting notes guidance](https://www.atlassian.com/software/confluence/templates/meeting-notes): "Assigning a specific person and a due date to each task keeps work moving forward."

## License

MIT
