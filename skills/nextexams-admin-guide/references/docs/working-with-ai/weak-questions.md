# Weak questions

Ask an AI assistant such as Claude to find the questions of a Next Exams exam that do not work: too easy, too hard, unclear, or with a wrong answer key. It reads the item analysis, explains what is likely wrong with each question, proposes a rewrite, and saves it only after you approve. Learners who already answered keep their grades.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Results** at **Read** and **Question bank** at **Read & write**. The **Analytics & Reports** app must be on.

## What you can ask

```text
Which questions in the Chemistry mock exam do not work well?
Question 12 has a negative discrimination. Is the answer key wrong?
Rewrite the three weakest questions of the Algebra test, then show me before and after.
Fix the typo in question 88 of the bank.
Retire the questions nearly everyone gets right in the Safety induction.
```

Many AI tools show the server's prompt **Review weak questions** as a command. It asks for the exam.

## How the assistant finds them

It reads the exam's item analysis and picks the questions with:

- **discrimination below 0.2**: the question does not separate strong learners from weak ones;
- **a negative discrimination**: strong learners did worse than weak ones, the usual sign of a wrong key;
- **difficulty above 0.95**: nearly everyone got it right;
- **difficulty below 0.2**: nearly everyone got it wrong.

With fewer than about 20 answers, it says the figures are only a hint.

For each question it then reads the question and its answer key, and says what is likely wrong: a wrong key, two answers that could both be right, an unclear question, a wrong choice that gives the answer away, or a topic that was not taught. It proposes a rewrite and **waits for you**.

## How a fix is saved

What happens depends on what changes and on whether learners have answered the question.

| The change | What happens |
|---|---|
| The wording: the question text, the explanation, the text of a choice | Saved in place. Old attempts keep their grades |
| The answer (which choice is right, the accepted answers, the order, the pairs) on a question **nobody has answered** | Saved in place |
| The answer on a question learners **have answered** | Refused at first, with the list of exams that use the question |

In the last case, the assistant tells you what that means and asks. With your go-ahead, it saves the fix as a **new version**:

1. A new question is made with the corrected answer.
2. The exams you name ask the new version from now on.
3. Attempts already handed in keep being graded against the old version, so nobody's grade changes behind their back.

A new version cannot be undone with **Undo**. The old version is kept for the attempts that used it.

To correct the grades of past attempts after a wrong key, re-grade them in **Attempts**; the assistant cannot change an automatic grade.

## Retire a question

A question that cannot be saved is better retired: it is no longer drawn into new attempts or offered when building exams, and old attempts keep their answers and grades. Nothing is deleted, and **Undo** publishes it again.

## Two people at once

The assistant reads a question before it changes it. If someone else saves the question in between, its change is refused and it reads the question again, so it never overwrites a newer change.

## Undo and dry run

Every fix is listed on the **Changes** tab of **Configuration → MCP Server** for 30 days, with **Undo**, except a new version. Ask for a "dry run first" to see the result without saving it.

*The item analysis the assistant reads. You can check its figures here, in Analytics.*

## What it cannot do

- It cannot delete a question. It can only retire it.
- It cannot change a question's type, or fix cloze, EMQ, speaking and visual questions; those are edited in the question editor.
- It cannot change pictures or audio in a question.

## Related pages

- [Question bank: versioning](../features/question-bank.md)
- [Analytics and reports](../features/analytics-and-reports.md)
- [Results reports](results-reports.md)
- [Question variants](question-variants.md)
