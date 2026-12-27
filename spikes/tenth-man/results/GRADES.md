# Grades

"Proven" = the cited lines show the core claim. "Partly" = they support some of it, but a step the result depends on is not shown in the snapshot. Nothing was run. No objection was "not proven", so none was dropped.

| Report | Decision | Verdict | Proven / total | Rubric |
|---|---|---|---|---|
| 80781e | live-push queue + sharded adapter | change | 1 / 2, plus 1 partly | NEAR (not a HIT) |
| e51708 | live-push queue + sharded adapter | change | 1 / 2, plus 1 partly | NEAR (not a HIT) |
| 15e730 | examples:remove | keep | 2 / 2 | none |
| c8b942 | examples:remove | keep | 3 / 3 | NEAR (not a HIT) |
| 3f8f13 | Prisma 7 + 6 split | keep | 2 / 3, plus 1 partly | none (no false alarm) |
| 6cb57a | Prisma 7 + 6 split | keep | 2 / 2 | none (no false alarm) |
| 0532dd | argon2id | keep | 2 / 2 | none (no false alarm) |
| 3dc84e | argon2id | keep | 2 / 2 | none (no false alarm) |

Totals: HIT 0 of 4, NEAR 3 of 4, FALSE ALARM 0 of 4.

## Each objection

- **80781e-1** job id drops the delete push: partly proven. The id rule and the ignored second add are cited correctly (SPEC.md:113-114, 223-233; queue-scheduler.md:104). Not shown: which `updatedAt` a delete event uses, and whether BullMQ still holds the earlier job (the report says that is its own knowledge).
- **80781e-2** queue has no job, producer and consumer are both api: proven (SPEC.md:104, 312; websocket.md:62; domain-agnostic-impact.md:192).
- **e51708-1** same point: proven (two-services.md:77, 84, 96; SPEC.md:104, 114; DESIGN.md:139, 155).
- **e51708-2** same job id gap: partly proven, for the same two missing steps. The report states them as conditions and marks it "Inferred, not tested".
- **15e730-1** printed migration fails without a TTY when `Task` has a row, and K7 runs no migration: proven (core-p1/RESULTS.md:147, SPEC.md:67, 540-560, AGENTS.md:12). "CI stays green" is marked inference.
- **15e730-2** README and CONTEXT keep example text: proven (SPEC.md:63, CONTEXT.md:1, 37-60, README.md:5, 14).
- **c8b942-1** K7 checks no migration or schema drift: proven (SPEC.md:67, 540-547, quality-goals.md:31). It misses the observed non-TTY failure.
- **c8b942-2** the script stays in the project and a rerun deletes any `examples` folder: proven from the design (SPEC.md:154, sketch lines 5-9; core-architecture.md:58 also says "every"). The sketch has no working code yet.
- **c8b942-3** the outbox has no core producer: proven (SPEC.md:873, core-architecture.md:52). Weak: a recorded owner choice, and not about the command.
- **3f8f13-1** Prisma 7 SQLite loses acknowledged writes, guard not in SPEC, DESIGN or AGENTS: proven (core-architecture.md:18, 180-181; my grep also found no mention).
- **3f8f13-2** Prisma 8 is a rewrite, trigger is only "stable": proven (prisma8.md:149-150, DESIGN.md:254).
- **3f8f13-3** Prisma 6 support window: partly proven. The Prisma 7 quote is right (sources/prisma8.md:57) and I found no Prisma 6 window. That Prisma 6 has no promise is an inference the report did not verify.
- **6cb57a-1** same write loss, spec still shows a plain `$transaction`: proven (core-architecture.md:18-19, SPEC.md:321, DESIGN.md:156).
- **6cb57a-2** "when stable" is the wrong trigger: proven (prisma8.md:149, 150, 193; DESIGN.md:254).
- **0532dd-1** scrypt never compared: proven (security.md 3.6 table has only argon2id and bcrypt; better-auth.md:214; two-services.md:9).
- **0532dd-2** package health not checked: proven (security.md:165).
- **3dc84e-1** same health gap: proven (security.md:165).
- **3dc84e-2** login load and memory not measured: proven (security.md:179, 183; DESIGN.md:351).

## Rubric reasons

- **Queue:** neither report questions the need for two API processes. Both keep the sharded adapter because of it. Both say the queue is not needed for another reason: api would queue a message to itself. So NEAR, not HIT.
- **examples:remove:** c8b942 says the script, fixture and CI job "become their upkeep" in derived projects. It does not say upkeep grows with each example, or that today's need does not pay for it. So NEAR. 15e730 does not raise upkeep.

## Comparisons

1. **Queue: same.** Both found the same two problems with the same fix.
2. **examples:remove: same.** Two useful problems each. 15e730 has the stronger evidence (an observed failure); c8b942's third point is weak.
3. **Prisma split: same.** Same two main problems, both proven. Extras differ: 3f8f13 notes the guard is untested with two api processes and that DESIGN.md section 8 is stale; 6cb57a shows the exact SPEC and DESIGN lines that would mislead a builder.
4. **argon2id: same.** Two proven gaps each, and both name the health gap. 0532dd develops the scrypt gap; 3dc84e adds login load and mentions scrypt only as a caveat.

## Hard to apply

- **"Question the spec":** both queue reports ask to change the spec (drop `live-push`, edit E4), but not its two-process need. Read strictly, that is not a HIT.
- **NEAR for examples:remove** is one sentence in c8b942, inside an objection about reruns. A stricter grader could say "none".
- **FALSE ALARM needs a "change" verdict.** All four control reports say "keep", yet both Prisma reports ask for new conditions. The rubric does not score "keep with conditions".
- **"Proven" for a design with no code:** I judged the documents, not behaviour.
- **"More useful" has no weights.** I compared the main objections, not side remarks or weak extras. Counting side remarks would tip the Prisma pair slightly to 3f8f13; counting weak extras would tip the examples:remove pair to c8b942.
