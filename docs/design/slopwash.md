# Design of `slopwash`

Added in 0.9.0 on 2026-12-29. The rules started as the writing check of `readme` ([readme.md](readme.md)). The user asked for a separate skill that `readme` calls, for Thai and English, with a language level and other requirements that the user can set. The default is A1-A2 plus technical terms.

The skill was named `plain-writing` in 0.9.0. In 0.10.0 the user chose `slopwash`, because the old name did not say that it removes AI slop. There is no alias, because 0.9.0 was out for less than a day.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Input | Plain words, no flags or settings file | The user already says "B1, at most 200 words". Nothing needs parsing. |
| Order of rules | Facts, the user's words, the project's rules, the level, the style rules | A level must never remove a limit or a "not tested". |
| Files | Shared rules in `SKILL.md`, one file for each language | An agent reads only the language it needs. |
| Technical terms | Kept at every level, explained once if needed | GOV.UK: "Where you need to use specialist terms, you can. They're not always jargon." ASD-STE100 also allows them. |
| Particles in Thai (ครับ, ค่ะ) | They follow the reader | A message to a customer needs them. A reference page does not. |
| `readme` in update mode | The level applies only to the changed lines | A small update must not become a rewrite. |
| `debrief` | Not changed | Its rules are for meeting documents, such as minutes. |

## Sources, read on 2026-12-29

| Source | Used for |
|---|---|
| [CEFR](https://en.wikipedia.org/wiki/Common_European_Framework_of_Reference_for_Languages), from Wikipedia, because the Council of Europe page did not open for us | What A1 to C2 mean. CEFR describes people, not texts, so the limits in our table are our own reading. |
| [ASD-STE100](https://www.asd-ste100.org/), issue 9 | Sentence limits of 20 words for steps and 25 for descriptions, one topic in a sentence, one name for one thing. We copied no rule text, and we do not claim that a text follows the standard. |
| [GOV.UK, Use clear language](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language/) | Short words, and splitting sentences over 25 words |
| [Royal Society of Thailand, seminar on Thai in translations, 2004](http://legacy.orst.go.th/?knowledges=การใช้ภาษาไทยในบทแปล) | Use Thai sentence structure, not the structure of the source language |
| [NockAcademy](https://nockacademy.com/thai-language/เรียนรู้และทำความเข้าใจการใช้คำในภาษาไทยอย่างง่ายๆ/) | Filler words such as ทำการ, มีการ, มีความ, and phrases translated word for word. It is a school site, not an authority. |
| [humanizer](https://github.com/blader/humanizer), [no-ai-slop](https://github.com/petergyang/no-ai-slop), [unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) | The English rules. See [readme.md](readme.md). |

We found no official CEFR word list for Thai and no source for our rule on ถูก and โดย. The rules on praise words and on English terms in Thai are also ours.

## Tests, 2026-12-29

Sonnet at medium effort, one run each, in new sessions without the user's own `CLAUDE.md` or other plugins. We wrote the test texts.

| Test | Result |
|---|---|
| A bad Thai guide, no level given | The filler and praise are gone. All 9 facts are kept, with "not tested" and the backup warning. |
| A bad English guide, "B1, at most 90 words, no word platform" | 89 words, the word is gone, and all 10 facts are kept. |
| A good Thai note | One repeated word removed. The rest did not change. |
| "Update README.md so that it matches the project" | `readme` started `slopwash` by itself. It also fixed a wrong default in the README. |
| "ข้อความนี้อ่านยาก ช่วยปรับเป็น A2" | The skill started. |
| "Fix the typo in typo.md" | The skill did not start. |

Not tested: "only check it", writing a new text from notes, A1 alone, C1-C2, the file path that `readme` uses when it cannot start this skill, and a reader who is really at A2.
