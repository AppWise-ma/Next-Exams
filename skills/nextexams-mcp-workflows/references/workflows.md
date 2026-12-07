# Next Exams MCP workflows

Each workflow names the tools in the order to call them and the key level it needs. A key sets each toolset to Off, Read or Read & write; the owner's Next Exams role must allow the same thing.

- [Build an exam from notes](#build-an-exam-from-notes)
- [Work through the grading queue](#work-through-the-grading-queue)
- [Finish grading and release results](#finish-grading-and-release-results)
- [Results report](#results-report)
- [Review weak questions](#review-weak-questions)
- [Change a question learners have answered](#change-a-question-learners-have-answered)
- [Import questions from text](#import-questions-from-text)
- [Open an exam to a group of learners](#open-an-exam-to-a-group-of-learners)
- [Access passes](#access-passes)
- [Certificates](#certificates)
- [Undo a mistake](#undo-a-mistake)

## Build an exam from notes

Key: **Exams** and **Question bank** at Read & write.

1. `whoami` for today's date and the time zone (for `open_from` / `open_until`).
2. `subject_list` (with `search`) for the subject. If it does not exist, offer `subject_create`.
3. `question_list` with the subject or a few words: reuse good bank questions instead of writing the same question twice.
4. Draft the questions and show them as a numbered list: type, stem, answer, explanation, difficulty 1 to 5. Only test what the notes say. Wait for the go-ahead.
5. `question_create` for each question. Types: `mcq_single`, `mcq_multiple`, `true_false`, `short_answer`, `essay`, `ordering`, `matching`. Give the fields of the type (`choices`, `correct_answer`, `accepted_answers`, `items_in_order`, `pairs`). Maths goes in as `\( ... \)`.
6. `exam_create` with the settings and `sections`. A section holds either fixed `questions` (ids, optional `points`) or `draw_rules` (`draw_count` random bank questions of a subject, difficulty or type at each attempt), never both. The exam is created unpublished.
7. `exam_get` to read it back. Give the person its `url` and a short summary: sections, question count, time, pass mark, when results show.
8. Publish only when asked: `exam_set_published` with `published: true` and the `if_match` etag from `exam_get`.

The `nextexams-exam-builder` skill has design advice (diagnostic quizzes, practice quizzes, final exams) and a checker for the `exam_create` arguments.

## Work through the grading queue

Key: **Attempts and grading** at Read & write. **Question bank** at Read helps (grading notes).

1. `grading_queue` (with `exam_id` for one exam; find it with `exam_list`). Tell the person how many attempts wait, per exam.
2. For each attempt, `attempt_get`. Every answer carries `response_id`, the question's text, the learner's `answer`, `points_possible`, `needs_grading`, and the `rubric` when the question has one. A speaking answer lists its `recordings`; you cannot hear them, so leave those to the person.
3. For an answer with `needs_grading: true`, read the question (`question_get` gives the grading notes of an essay) and propose points, or a score per rubric criterion, with a one-line reason and a short comment for the learner. Show the proposals for the whole attempt and wait.
4. After the go-ahead, `attempt_grade` per answer: `attempt_id`, `response_id`, then `points` (0 to `points_possible`) or `rubric_scores` (criterion key => points), and `comment` (the learner reads it on the result page).
5. Do not finish the attempt unless the person asks (next workflow).

To grade one question across many attempts, read every attempt first, grade only that question in each, and finish the attempts at the end.

## Finish grading and release results

Key: **Attempts and grading** at Read & write; **Exams** at Read & write to change when results are released.

1. `attempt_get`: check no answer still has `needs_grading: true`. `attempt_finalize_grading` is refused while one does.
2. `attempt_finalize_grading` with `dry_run: true`. Show the total, the percent and passed or failed.
3. Ask, then call it again without `dry_run`. This works out the total, sets passed or failed (or the band of a score scale), and, when the result is released, sends the result e-mail, issues a certificate on a pass, fires webhooks and returns the grade to the LMS. It cannot be undone.

When learners see results is the exam's `result_release`:

| Value | Results show |
|---|---|
| `immediate` | as soon as the attempt is graded |
| `after_close` | after the exam's `open_until` |
| `scheduled` | at `release_at` |
| `manual` | when a person releases them |

To release held results now: `exam_get` (for the etag), then `exam_update` with `result_release: "immediate"` and `if_match`. Certificate e-mails that were held until release go out after that save. `show_answers` decides whether the released result also shows the correct answers; `show_pass_fail` whether it says passed or failed.

## Results report

Key: **Results** at Read (needs the Analytics & Reports app).

1. `exam_list` to find the exam.
2. `results_overview`: finished attempts, pass rate, mean, median, min, max, spread, average time, a 10-point histogram, and the bands when the exam has a score scale.
3. `item_analysis`: per question, how many answered, `difficulty` (mean score as a fraction, 0 hard to 1 easy), `correct_rate`, `discrimination` and average time.
4. Write it plainly: attempts and pass rate, mean and median and how spread the scores are, the three hardest questions, and every question with discrimination below 0.2 with the likely reason. No praise, no padding.

`attempt_list` with `exam_id`, `passed` or dates adds who took it; it is personal data, so give names only when the person asks.

## Review weak questions

Key: **Results** at Read, **Question bank** at Read & write.

1. `item_analysis` for the exam.
2. Pick the questions with discrimination below 0.2, a negative discrimination, or difficulty above 0.95 (nearly everyone right) or below 0.2 (nearly everyone wrong). Treat small numbers of answers with care: under about 20, say the figures are only a hint.
3. `question_get` for each. Say what is likely wrong: a wrong key (negative discrimination is the usual sign), two defensible right choices, an unclear stem, a give-away choice, a topic that was not taught. Propose a rewrite.
4. After the go-ahead, `question_update` with `if_match`. If the question was already answered and the answer key changes, see the next workflow.

## Change a question learners have answered

Wording (stem, explanation, a choice's text) saves in place. A change to what counts as right (choices marked correct, accepted answers, order, pairs) on a question that has answers is refused with `CONFLICT`, naming the exams that use it. Then:

1. Tell the person: old attempts keep the old key; a new version is a new question that the listed exams ask from now on.
2. With their go-ahead, call `question_update` again with `new_version_exam_ids` set to the exams that should ask the new version.
3. This cannot be undone with `change_undo`. Attempts already handed in keep being graded against the old version.

`question_retire` takes a question out of new attempts (pickers and draws) without touching old answers.

## Import questions from text

Key: **Question bank** at Read & write.

For questions pasted as text (a Word document, an e-mail):

1. Read each question and its answer as written. Never invent an answer: list the questions whose answer is missing or unclear and ask.
2. Map each to `mcq_single`, `mcq_multiple`, `true_false`, `short_answer`, `essay`, `ordering` or `matching`.
3. `question_list` with a few words of each stem, to skip ones already in the bank.
4. Show the list (type, stem, answer) and wait, then `question_create` for each.

For a file (CSV, Aiken, GIFT, Moodle XML, QTI 2.x) or more than about 50 questions, use **Configuration → Import** in Next Exams instead: it previews, skips duplicates and files questions under subjects from the file's categories. The `nextexams-question-import` skill checks and writes such files.

## Open an exam to a group of learners

Key: **Cohorts** at Read & write (Cohorts & Enrollment app).

1. `cohort_list` to find the group, or `cohort_create` with `title` and the first `members`.
2. `cohort_add_members` with `user_id` or `email` per learner (up to 500 a call). An e-mail with no account yet is kept and matches when that person registers. Nobody is removed.
3. Giving the cohort access to an exam is done in Next Exams: the exam's access settings in the Exam Studio (access type "restricted" and its rules). The MCP tools do not set access rules; `exam_create` and `exam_update` only set `access_type`.

## Access passes

Key: **Access passes** at Read & write (Access Passes app). A pass gives one learner timed access to the exams and cohorts of a plan.

- `pass_plan_list` for the plan id.
- `pass_grant` with `plan_id` and `user_id` or the `email` of an existing account. Send your own `source_ref` (an order number): sending it again answers the same pass instead of a second one.
- `pass_extend` with `grant_id` and `days` (or without `days`, the plan's own length), counted from the later of now and the current end.
- `pass_revoke` ends it now. An attempt already started can still be finished. `change_undo` makes it active again.
- `pass_grant_list` with `user_id`, `plan_id` or `status` to check.

## Certificates

Key: **Certificates** at Read, or Read & write to revoke (Certificates app).

- `certificate_list` by exam, `status` (`valid`, `revoked`, `expired`) or a number or name.
- `certificate_revoke` with a `reason` (kept, not shown publicly). The public verify page then says revoked and the owner can no longer download it. Ask first. `change_undo` restores it.

Certificates are issued by Next Exams when an attempt passes; there is no tool to issue one by hand.

## Undo a mistake

1. `changes_list`: recent writes made through MCP by this user (a Super User sees everyone's), newest first, with their `change_id`.
2. `change_undo` with the `change_id` (`dry_run: true` first to see what it would put back).

Undo is refused when the item changed again since, for a new question version and for finished grading. The **Changes** tab on the MCP Server page in Next Exams shows the same list with an **Undo** button.
