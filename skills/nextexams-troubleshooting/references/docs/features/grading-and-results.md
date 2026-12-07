# Grading and Results

Grading happens in two passes. When an attempt is submitted, everything that can be scored by machine is scored immediately. Anything that needs a human — essays and spoken answers — is queued for a grader, and the attempt is not considered fully graded until that marking is done.

What the examinee sees, and when, is a separate decision controlled per exam.

---

## Automatic grading

Fourteen of the sixteen question types grade themselves at submission; essay and [speaking](speaking-questions.md) are marked by a person.

| Type | How it is scored |
|---|---|
| Multiple choice (single) | The chosen option is correct, or it is not. |
| Multiple choice (multiple) | Compared against the full correct set, with optional partial credit. |
| True / false | As single-answer multiple choice. |
| Short answer | Compared against the accepted-answer list, with trimming, case handling, regular expressions or numeric tolerance as configured. |
| Ordering | Scored per position. |
| Matching | Scored per pair. |
| Extended matching | Scored per stem against the shared option bank. |
| Cloze | Scored per blank. |

Partial credit is per question, and follows one of two policies: **all or nothing**, or **proportional**. All-or-nothing is the default, so a question awards partial marks only when you ask it to.

A multiple-answer question can also use **negative marking**, so a wrong answer costs points instead of scoring nothing:

| Policy | Without negative marking | With negative marking |
|---|---|---|
| All or nothing | Exactly the right set scores the points; anything else scores 0 | Exactly the right set scores the points; any other answer costs the points |
| Proportional | Each right pick earns a share, each wrong pick cancels one, never below 0 | The same, but it can go down to minus the question's points |

A question left blank scores 0 either way, and **an attempt's total never goes below 0**: a paper of wrong answers scores 0, not a negative number. Negative marking is off unless you switch it on for a question.

> **Note:** blank is not the same as wrong. Next Exams treats `0`, `"0"` and `false` as real answers rather than emptiness, so a learner who answers zero is recorded as having answered — which matters for progress counts, for the question navigator, and for anyone watching the live monitor.

---

## Manual grading

Essays and spoken answers go to a person.

1. Open **Results → Attempts** and find the attempt. Attempts awaiting marking are identifiable in the list.
2. Open the attempt and work through its essay and speaking responses, awarding points and adding feedback. A speaking response lists each recorded take with a player — see [Speaking questions](speaking-questions.md#marking).
3. Save. When no ungraded responses remain, the attempt is finalised and its overall result computed.

Two things happen automatically around this:

- **The review stays locked while marking is outstanding.** The examinee sees a pending notice, not a partial score. This is deliberate — a half-marked paper is misleading, and a learner who sees one will draw the wrong conclusion.
- **An optional email tells you there is work waiting.** When an attempt is submitted with essays in it, an administrator notification can be sent. It is off by default.

Marking saves as you type, so there is no separate save step per response.

---

## Rubrics

An essay question can carry a **rubric**: a list of named criteria, each with its own maximum. The grader then scores each criterion separately, with a note against each, instead of putting one number against the whole answer.

| Element | What it does |
|---|---|
| Criterion label | What is being judged — "Clear structure and paragraphing", "Grammatical accuracy" |
| Criterion points | The maximum for that criterion |
| Criterion note | Free text explaining that particular score |
| Grader comment | One overall comment on the response |

The awarded points are the sum of the criterion scores. If the rubric's total does not match the question's own points, the editor warns you, and **grading clamps the result to the question's points** rather than letting a mis-specified rubric inflate a score.

Rubrics are optional — an essay with no rubric is marked with a single points field and a comment. Two related settings live alongside the rubric on an essay question: a **minimum** and **maximum word count**. The examinee is told them under the answer box and sees a live word count while writing. The maximum is a hard limit: once it is reached, further words are not taken, and a screen reader announces it. The minimum is a notice only, so a shorter answer can still be handed in. Without JavaScript the examinee is told the limits but nothing counts or stops them, so a grader can still meet an answer over the maximum.

> **Note:** a rubric is a structure for the human marker, not an automatic grader. Nothing in the rubric is scored by machine; it exists to make marking consistent between graders and to show the examinee where the marks went.

---

## Result release

Releasing a result is a per-exam policy, not a global one.

| Policy | When the examinee sees their score |
|---|---|
| Immediate | As soon as grading completes |
| After close | Once the exam's closing time has passed |
| Scheduled | At an absolute time you set |
| Manual | Only when you release it explicitly |

**Showing the correct answers is a separate switch.** You can publish a score while keeping the paper hidden — useful when the same questions are still in use for other candidates.

Everything on the result page inherits this gating, including the per-exam pass and fail messages, so nothing leaks before release.

---

## What the result page shows

| Element | Shown when |
|---|---|
| Pass or fail banner | Results are released |
| Score, maximum and percentage | Results are released. The exam's **Show the score as** setting picks percentage, points or both — see [How the score is shown](#how-the-score-is-shown) |
| Scaled score and grade | Results are released, and the exam has a [score scale](https://www.nextsoftware.dev/documentation/next-exams/features/score-scales) |
| Pass or fail message | Results are released, the exam shows pass / fail, and defines the message |
| Result message | Results are released, the exam [hides pass / fail](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder#hiding-pass-and-fail), and defines one |
| Per-subject breakdown | Results are released, the attempt is fully graded, and the paper spans two or more subjects |
| Score by part | Results are released, and the exam has [parts](https://www.nextsoftware.dev/documentation/next-exams/features/exam-parts) |
| Question-by-question review, with each answer beside the correct one | Results are released and the exam reveals answers — see [Answer review](#answer-review) |
| Listening transcripts | Results are released, the exam reveals answers, and a part's recording has a transcript |
| Certificate download | A certificate was issued for this attempt |
| Pending notice | Marking is still outstanding |

---

## Answer review

When the exam reveals answers, each question on the result page shows **Your answer** beside the **Correct answer**, marked *Correct*, *Incorrect* or *Partial*.

| Type | What is shown |
|---|---|
| Multiple choice, true/false | The options chosen, and the right ones, then **On your answer:** the feedback written for each option chosen, when the option has some |
| Short answer | The answer given, and the accepted answers (with the tolerance, for a number). A regular-expression answer is never printed: the review says *Any answer matching the expected pattern* |
| Ordering | The order given against the correct order |
| Matching, extended matching | Each item with the match chosen and the right one |
| Cloze | Each gap with what was written and what was expected |
| Visual types | The type's own review: the area chosen, how much of a region was marked, how many pieces are in place |

Maths in an answer, the option feedback and the explanation is typeset at the same size as the question, so small marks such as the minus in `\sin^{-1}` stay readable.

**The review always agrees with the grade.** Whether an answer is shown as right comes from the same rule that scored it, so the review can never call right what the grade called wrong. An answer still waiting for a person shows *Pending* and no points yet.

An exam with [parts](https://www.nextsoftware.dev/documentation/next-exams/features/exam-parts) heads the review part by part, and adds a **Score by part** card: points per part, in the order the learner took them. A part with an answer awaiting marking shows *Awaiting marking* instead of a number.

---

## Per-subject breakdown

When an exam covers more than one subject, the result page reports how the examinee did in each one.

- Responses are bucketed by the subject their question belongs to, and points awarded and available are summed per subject.
- Subjects are listed **weakest first**, so the problem is the first thing read.
- Any subject scoring below the exam's pass mark is flagged **Needs review**. On an exam that [hides pass / fail](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder#hiding-pass-and-fail), this is all the pass mark does for the learner.
- A closing hint names the areas to concentrate on.

The same breakdown appears under each row of **My Attempts** (a **Score by subject** link that opens it), and the [My progress by subject](https://www.nextsoftware.dev/documentation/next-exams/features/my-progress) page combines every released result of the learner.

The breakdown is skipped when it would say nothing — a single-subject paper adds no information by being split, and questions with no subject are excluded rather than bucketed into an "unknown" row.

---

## How the score is shown

Each exam has a **Show the score as** setting under **Results** in the Exam Studio:

| Choice | The learner sees |
|---|---|
| Percentage (default) | 35% |
| Points | 7 / 20 |
| Points and percentage | 7 / 20 (35%) |

It applies everywhere the learner reads a score: the result page, the exam's start card (and embeds of it), **My Attempts** and the **My Results** module. With *Points* the result page reads "Score: 7 / 20 points"; the other two keep the full line, "Score: 35% (7 / 20 points)". An exam with a [score scale](https://www.nextsoftware.dev/documentation/next-exams/features/score-scales) leads with the scaled score and grade, and this setting decides how the raw score beside it is written.

The default for new exams is **Show the score as, on new exams** under **Configuration → Settings → Taking modes**. Exams created before 6.5.0 show the percentage, as before.

---

## Locked review

An exam can lock an attempt's review after it has been seen, so a candidate cannot keep the paper open as a revision aid or share a live rendering of it. Practice attempts are never locked, whatever the exam's policy says.

---

## Exporting results

Attempts can be exported to CSV, filtered exactly as they are on screen — by exam, status and submission date range. The export contains the examinee, exam, status, score, maximum, percentage, pass state, time spent and submission time.

For question-level statistics rather than per-attempt rows, see [Analytics and reports](https://www.nextsoftware.dev/documentation/next-exams/features/analytics-and-reports).

---

## Access control

| Action | Required permission |
|---|---|
| View attempts | `attempts` — **view** |
| Grade an attempt | `attempts` — the grading action |
| Delete an attempt | `attempts` — **delete** |
| Export attempts to CSV | `attempts` — **view** |
| Release results manually | `exams` — **edit**, since release is an exam setting |

An examinee always sees their own result, subject to the release policy, without needing any permission.

---

## See also

- [Exam Runner](../features/exam-runner.md)
- [Score scales](https://www.nextsoftware.dev/documentation/next-exams/features/score-scales)
- [Speaking questions](speaking-questions.md)
- [Analytics and reports](https://www.nextsoftware.dev/documentation/next-exams/features/analytics-and-reports)
- [Certificates](../features/certificates.md)
- [Notifications](../configuration/notifications.md)
