# Designing exams for Next Exams

## Three patterns

### Diagnostic quiz or placement test

Finds out what a learner already knows, topic by topic, so the result says what to work on.

- One section per topic, 3 to 5 questions each, from easy to hard (for example difficulty 1, 2, 2, 4).
- Draw rules per topic and difficulty give each learner a different paper of the same shape. Fixed questions give everyone the same paper, which is easier to compare.
- Wrong choices built from real mistakes, each with `feedback` naming the mistake. That is what makes it diagnostic.
- `attempt_mode: "exam"`, a short time limit or none, 1 or 2 attempts, `result_release: "immediate"`, `show_answers: true`. A pass mark is optional; `show_pass_fail: false` when the quiz is not about passing.
- After the first attempts, `item_analysis` shows which questions do not work (see the `nextexams-mcp-workflows` skill, "Review weak questions").

Example: [../examples/diagnostic-quiz.json](../examples/diagnostic-quiz.json).

### Practice quiz

Learning by doing: as many tries as the learner wants.

- `attempt_mode: "practice"`. Practice ignores the time limit, the attempt cap and the cooldown, and never locks.
- Explanations and per-choice `feedback` on every question: learners read them after answering.
- Whether answers are checked one by one or at the end is the exam's practice reveal setting, set in the Exam Studio.
- `shuffle_questions` and `shuffle_options` on, so a retry is not the same paper.

Example: [../examples/practice-quiz.json](../examples/practice-quiz.json).

### Graded exam

- A window: `open_from` and `open_until` (the user's time zone).
- `time_limit_minutes`, `max_attempts: 1`, a `pass_mark`.
- Hold results until marking is done: `result_release: "manual"`, `"scheduled"` with `release_at`, or `"after_close"`. Essays and speaking answers wait for a grader in any case.
- `show_answers: false` when the questions will be used again.
- Access: `access_level` (a Joomla viewing level), `restricted` (cohorts, groups or users), `code` (an access code) or `pass` (an access pass). The level, rules, code or pass plan are then set in Next Exams.
- Large banks: one section per part with draw rules, so neighbours see different questions.

Example: [../examples/final-exam.json](../examples/final-exam.json).

## Writing questions

- **One idea per question.** The stem asks one clear thing; a learner who knows the topic should know what is asked before reading the choices.
- **Title** is a short name for the bank, not shown to learners: "Fractions: add unlike denominators".
- **Plausible wrong choices** that match real mistakes. 3 or 4 choices are enough. Avoid "all of the above", "none of the above", double negatives and trick wording. Keep choices about the same length; the longest choice is often guessed.
- **Only test what was taught.** When writing from notes, every answer must be in the notes.
- **Explanation** on every question: why the right answer is right. It shows on the result page when answers are shown.
- **Difficulty** 1 (easy) to 5 (hard): your estimate. Draw rules can filter on it.
- **Maths** as `\( ... \)` inline or `\[ ... \]` on its own line, in stems, choices and explanations.
- **Points**: `default_points` on the question; an exam can override it per question (`points`) or per draw rule.

Per type:

| Type | Fields | Notes |
|---|---|---|
| `mcq_single` | `choices` with exactly one `correct: true` | The default type. |
| `mcq_multiple` | `choices`, at least one correct | Say "Choose all that apply" in the stem. |
| `true_false` | `correct_answer` | Use for clear facts only; a learner guesses right half the time. |
| `short_answer` | `accepted_answers`, `case_sensitive`, `numeric`, `tolerance` | List every spelling that counts. For numbers, `numeric: true` and a `tolerance`. |
| `essay` | `min_words`, `max_words`, `grading_notes` | Marked by a person. `grading_notes` tell the grader what to look for. |
| `ordering` | `items_in_order` | Shown shuffled. 3 to 6 items. |
| `matching` | `pairs` of `prompt` and `match` | 3 to 6 pairs; each match used once. |

Example questions: [../examples/questions.json](../examples/questions.json).

## Draw rules

A draw rule picks `draw_count` random questions from the bank at each attempt, filtered by `subject_id`, `difficulty` and `question_type`.

- It draws only published, approved bank questions. A question private to one exam is never drawn.
- Each question appears at most once per paper, even when two rules could pick it.
- When the bank holds fewer matching questions than `draw_count`, the paper is shorter. Check with `question_list` (same subject, type, difficulty) that there are enough, ideally at least twice as many as drawn.
- A rule with no filter draws from the whole bank: almost never what is meant.
- `points` on a rule sets the points of every question it draws.

## Settings reference

| Argument | Values | Default meaning |
|---|---|---|
| `time_limit_minutes` | 0 to 10080 | 0 = untimed |
| `max_attempts` | 0 to 1000 | 0 = unlimited |
| `pass_mark` | 0 to 100 | percent; with a score scale the band decides instead |
| `access_type` | `access_level`, `open`, `guest`, `code`, `restricted`, `pass` | `open` lets anyone start, guests by token |
| `attempt_mode` | `exam`, `practice` | |
| `result_release` | `immediate`, `after_close`, `manual`, `scheduled` | |
| `show_answers`, `show_pass_fail`, `shuffle_questions`, `shuffle_options` | true / false | |
| `open_from`, `open_until`, `release_at` | `YYYY-MM-DD HH:MM` | the user's time zone; empty = none |

Leave out what the person did not ask for: the exam keeps Next Exams' defaults, which an author can change later in the Exam Studio.
