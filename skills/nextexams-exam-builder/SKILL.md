---
name: nextexams-exam-builder
description: Design and build a quiz, diagnostic test, practice quiz or final exam in Next Exams (Joomla) - write good questions, choose settings (time, attempts, pass mark, result release, draw rules), check the exam_create arguments, then create it through the Next Exams MCP server. Use when someone asks to make a quiz, test, exam, placement test or question set, or to turn teaching material into questions for Next Exams.
---

# Build an exam in Next Exams

Next Exams keeps questions in a **bank** and builds **exams** from them. An exam has sections; a section holds either fixed questions or **draw rules** that pick N random bank questions of a subject, difficulty or type for each attempt. This skill covers the design; the calls are the "Build an exam from notes" workflow of the `nextexams-mcp-workflows` skill.

Needs an MCP key with **Exams** and **Question bank** at Read & write. Without MCP, the same design applies in the Exam Studio, and the questions can go in through an import file (`nextexams-question-import` skill).

## 1. Agree the plan first

Ask, in one short message, only what you cannot infer:

- purpose: diagnostic (what do they know?), practice (learn by doing), or graded exam;
- topics, and how many questions per topic;
- time limit, attempts, pass mark, and when learners see their result.

Then pick a pattern from [references/exam-design.md](references/exam-design.md) and the matching example in [examples/](examples/).

## 2. Reuse, then write

- `subject_list`: one subject per topic (sub-subjects under a parent). `subject_create` if missing.
- `question_list` with the subject: reuse good questions; do not write duplicates.
- Write new questions with `question_create`. Rules for good questions are in [references/exam-design.md](references/exam-design.md#writing-questions). Show the draft list and wait for the go-ahead before creating.

`question_create` makes `mcq_single`, `mcq_multiple`, `true_false`, `short_answer`, `essay`, `ordering` and `matching`. Cloze, EMQ, speaking and the visual types (image choice, hotspot, image marking, range, graph, puzzle) are made in the question editor; say so if the material needs them.

## 3. Check the exam before sending it

Write the `exam_create` arguments to a file and run:

```bash
python scripts/validate_exam.py exam.json            # exam_create
python scripts/validate_exam.py exam.json --update   # exam_update (needs exam_id)
```

It checks the arguments against [references/exam-create.schema.json](references/exam-create.schema.json) (generated from the server) and the rules the server applies: a section holds questions **or** draw rules, never both; a question is placed once per exam; `open_until` after `open_from`. It warns about settings that are allowed but rarely meant. It cannot check ids: take them from `question_list` and `subject_list`.

## 4. Create, read back, publish when asked

1. `exam_create` (`dry_run: true` first if unsure). The exam is created **unpublished**.
2. `exam_get`: check the sections, question count and points. Give the person the `url` and a summary.
3. Only when the person asks: `exam_set_published` with `published: true` and `if_match` (the etag from `exam_get`).

Dates (`open_from`, `open_until`, `release_at`) are `YYYY-MM-DD HH:MM` in the user's time zone; `whoami` gives the zone and today's date.

## 5. Settings the tools do not set

These are set in the Exam Studio: parts with passages, part timers and listening audio; access codes and the rules of a restricted exam (cohorts, groups, users); a score scale; a certificate template; pause, cooldown, integrity and full-screen options. When the design needs one, say which setting to change after the exam is created.

## Files

- [references/exam-design.md](references/exam-design.md): patterns (diagnostic, practice, graded exam), question writing, draw rules, settings.
- [references/exam-create.schema.json](references/exam-create.schema.json), [references/question-create.schema.json](references/question-create.schema.json): the tool arguments, generated from the server.
- [examples/](examples/): `diagnostic-quiz.json`, `practice-quiz.json`, `final-exam.json` (exam_create arguments; the ids are placeholders) and `questions.json` (question_create arguments).
- [scripts/validate_exam.py](scripts/validate_exam.py): the checker. Python 3, standard library only.
