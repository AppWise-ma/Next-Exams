# Results reports

Ask an AI assistant such as Claude for a results report of a Next Exams exam in plain language: how many took it, the pass rate, how the scores are spread, and which questions were hardest. It reads the same figures as the Analytics page and writes them up for a colleague, a head of department or a parent evening.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Results** at **Read**. The **Analytics & Reports** app must be on.
> - A Next Exams role that may see reports.

## What you can ask

```text
Write a results report for the Biology final.
How did the Safety induction go this month? Keep it to five lines.
Compare the pass rate of the two Chemistry mock exams.
Which three questions of the Algebra test were hardest, and why might that be?
Write a short summary of the French placement test for the head of department, without names.
```

Many AI tools show the server's prompt **Results report** as a command. It asks for the exam's name or number.

## What goes into the report

The assistant reads two things:

| From | What it gives |
|---|---|
| The results overview | Finished attempts, pass rate, mean, median, lowest and highest percent, the spread, the average time, a histogram in steps of 10%, and how many fell in each band when the exam has a score scale |
| The item analysis | For each question: how many answered, the difficulty (0 = everyone wrong, 1 = everyone right), the correct rate, the discrimination and the average time |

**Discrimination** says whether a question separates strong learners from weak ones: it compares how learners did on the question with how they did on the whole exam. Below 0.2 a question does that poorly. Below 0, strong learners did worse on it than weak ones, which often means a wrong answer key.

A plain report then says: the number of attempts and the pass rate, the mean and median and how spread the scores are, the three hardest questions, and each question with low discrimination with a likely reason. The mcp-workflows skill asks the assistant to write it that way, with no praise and no padding.

*The item analysis in Next Exams. The assistant reads the same figures.*

## Names and personal data

The overview and the item analysis hold no names. If you want to know who took the exam, the assistant can also list the attempts with the learners' names, but it gives names only when you ask. Think about who will read the report before you ask for names.

## Small numbers

With fewer than about 20 attempts, the figures are only a hint: one learner moves the percentages a lot. Ask the assistant to say so in the report.

## It changes nothing

A report only reads. Nothing is saved, so there is nothing to undo. To act on what the report finds, see [Weak questions](weak-questions.md).

## What it cannot do

- It reports on finished attempts. Attempts still in progress, or waiting for hand marking, are not in the figures yet.
- It cannot send the report by e-mail or schedule it. For reports Next Exams sends on a schedule, see [Analytics and reports](../features/analytics-and-reports.md).

## Related pages

- [Analytics and reports](../features/analytics-and-reports.md)
- [Weak questions](weak-questions.md)
- [Diagnostic tests](diagnostic-tests.md)
