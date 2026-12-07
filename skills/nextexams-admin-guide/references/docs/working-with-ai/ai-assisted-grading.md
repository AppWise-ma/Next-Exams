# AI grading

An AI assistant such as Claude can help you grade essays and other hand-marked answers in Next Exams: it reads each answer against the question, the grader's notes and the rubric, proposes points with a one-line reason and a comment for the learner, and saves the marks only after you approve them. Nothing is final until you finish the grading of an attempt.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Attempts and grading** at **Read & write**. **Question bank** at **Read** lets it read the grader's notes of an essay.
> - A Next Exams role that may grade attempts.
> - Recommended: the **nextexams-mcp-workflows** [skill](../agent-skills.md).

## What you can ask

```text
What is waiting to be graded?
Propose marks for the essays in the History mock exam. Do not save anything yet.
Grade question 3 across all attempts of the Biology final, using its rubric.
Show me your proposed marks for Dana's attempt with a reason for each.
Save the marks we agreed, but do not finish the attempts.
```

Many AI tools show the server's prompt **Work through the grading queue** as a command.

## How it works

1. **The queue.** The assistant lists the attempts with answers waiting for a person: essays, speaking answers and short answers set to hand marking, oldest first, per exam.
2. **One attempt at a time.** It reads the attempt: every answer with the question, the points possible, and the rubric criteria when the question has a rubric. For an essay it also reads the grader's notes.
3. **Proposals.** For each answer that waits, it proposes points, or a score per rubric criterion, with a one-line reason and a short comment for the learner. It shows all the proposals of the attempt and **waits for you**.
4. **You decide.** Change any mark or comment you disagree with, then tell it to save.
5. **It saves the marks** answer by answer. The learner sees the comment on their result page once results are released.

To grade one question across many attempts, the assistant reads every attempt first, grades only that question in each, and finishes the attempts at the end.

*An essay marked through the assistant: a score per rubric criterion and a comment for the learner, as the teacher approved them.*

## Nothing is final until you finish the grading

Saving a mark does not change the attempt's total yet. The total, pass or fail, and everything that follows come only when the attempt's grading is **finished**:

1. The assistant checks that no answer of the attempt still waits. Finishing is refused while one does.
2. It does a dry run and shows you the total, the percent and pass or fail.
3. Only when you say so, it finishes the grading.

Finishing works out the total and pass or fail, issues a certificate on a pass, fires webhooks and returns the grade to an LMS. The result e-mail goes out, with the score only once the result is released. **It cannot be undone**, so a careful assistant always asks first. You can also finish attempts yourself in **Attempts**.

### When learners see the result

Finishing does not override the exam's result policy. A learner sees their result when the exam says so: at once, after the exam closes, at a set time, or when you release it by hand. The assistant can release held results for you by changing the exam's release setting, if your key has **Exams** at **Read & write**.

## Undo a mark

Each saved mark is listed on the **Changes** tab of **Configuration → MCP Server** for 30 days. **Undo** puts the old mark back, as long as nobody has changed it since. A finished grading cannot be undone.

## What it cannot do

- **It cannot listen to speaking answers.** It sees that recordings exist and leaves those answers to you.
- It cannot see pictures a learner drew or marked in visual questions; those grade themselves.
- It does not decide alone: it proposes, you approve. It is a second reader, not the examiner.
- It can only grade attempts your role may grade.

Think about your institution's rules before you use an AI assistant on learners' work, and tell learners if your policy asks for it. The answers are personal data and are sent to the AI service you use.

## Related pages

- [Grading and results](../features/grading-and-results.md)
- [Speaking questions](../features/speaking-questions.md)
- [Results reports](results-reports.md)
- [Safety and control](safety-and-control.md)
