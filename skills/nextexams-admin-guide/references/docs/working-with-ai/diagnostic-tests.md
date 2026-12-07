# Diagnostic tests

Use an AI assistant such as Claude to build a diagnostic or placement test in Next Exams: a few random questions from each topic, so every learner gets a fair sample. Afterwards, the assistant reads the results per topic and tells you who needs which topic.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Exams** and **Question bank** at **Read & write**, and **Attempts and grading** at **Read** for the follow-up.
> - A question bank with your topics as subjects, and enough questions in each.
> - Recommended: the **nextexams-exam-builder** [skill](../agent-skills.md). It has a diagnostic pattern.

## What you can ask

```text
Make a 20-minute placement test for English: 4 random questions from each of the five grammar subjects.
Build a diagnostic quiz on algebra before the new unit. Learners should not see their score.
How many questions does each Chemistry subject have? Is it enough for a random test?
Which topics did the Year 9 class do worst on in the algebra diagnostic?
List the learners who scored under half on Fractions in the diagnostic.
```

## Build the test

1. **Check the bank.** The assistant lists your subjects and counts the questions in each. A random draw needs more questions than it draws, or every learner gets the same paper.
2. **Plan with you.** One section per topic, each with a draw rule such as "draw 4 questions of the subject Tenses, difficulty 2". The exam-builder skill suggests settings for a diagnostic: untimed or generous time, no pass mark that matters, results shown to you rather than the learner if you prefer.
3. **Fill the gaps.** If a topic has too few questions, the assistant offers to write more. See [Question variants](question-variants.md).
4. **Create it.** The exam is created unpublished. Open it in the Exam Studio, click **Preview** a few times to see different draws, then publish it.

Random draws only take questions from the bank, never questions private to one exam.

## Read the results per topic

After learners have taken the test, ask the assistant which topics each learner needs. Here is how it works it out:

1. It lists the finished attempts of the exam.
2. It reads each attempt with every answer and the points it got.
3. It looks up the subject of each question.
4. It adds up the points per subject, per learner, and tells you who is weak where.

This reads every attempt, so it takes a while for a large class. It is personal data: the assistant gives names only when you ask for them.

Learners can see this themselves too. When results are released, the result page breaks the score down per subject, weakest first, with a **Needs review** marker, and the **My progress by subject** page combines all their results. See [My progress](../features/my-progress.md).

*A learner's result with the score by subject. The assistant can give you the same view for a whole class.*

## Undo and dry run

The new exam and any new questions are on the **Changes** tab of **Configuration → MCP Server** for 30 days, with **Undo**. Ask for a "dry run first" to see the plan without saving it. Reading results changes nothing.

## What it cannot do

- It cannot decide who may take a follow-up exam. It can make a cohort of the learners who need a topic and add members, but the cohorts a restricted exam admits are set in the Exam Studio.
- Results by subject come from the assistant adding up the answers. Next Exams' own per-subject view is the learner's result page and **My progress by subject**.

## Related pages

- [AI Exam Builder](ai-exam-builder.md)
- [Exam Studio](../features/exam-builder.md)
- [Grading and results](../features/grading-and-results.md)
- [Learners and admin](learners-and-admin.md)
