# AI Exam Builder

Next Exams can build a Joomla exam from your lesson notes with an AI assistant such as Claude: it plans the topics, writes the questions with their answer keys, files them under subjects, and puts them into a draft exam with sections or random draws. You check the plan, then the exam, before anyone sees it.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Exams** and **Question bank** at **Read & write** (the quick choice **Build exams**).
> - Recommended: the **nextexams-exam-builder** and **nextexams-mcp-workflows** [skills](../agent-skills.md).

## What you can ask

```text
Build a 15-question quiz on fractions from these notes. Use the Fractions subject.
Turn this syllabus into a 40-minute end-of-unit test, pass mark 60%, one attempt.
Make a practice quiz on the French Revolution that learners can repeat as often as they like.
Plan a final exam with 10 random questions from each chapter of the Biology bank.
Build a short check-in quiz for Monday from the attached lesson plan. Do not publish it.
```

Many AI tools also show the server's ready-made prompt **Build an exam from notes** as a command. It asks for your notes, how many questions and the subject.

## How the assistant builds an exam

1. **It agrees the plan with you.** Purpose (diagnostic, practice or graded exam), topics, how many questions per topic, time limit, attempts, pass mark, and when learners see their result. The exam-builder skill asks only what it cannot work out from your notes.
2. **It finds the subjects.** It looks up your subjects and offers to create one that is missing.
3. **It reuses before it writes.** It searches the question bank so the same question is not written twice.
4. **It shows the draft questions** as a numbered list: type, question, answer, explanation, difficulty from 1 to 5. It only tests what your notes say. **It waits for your go-ahead.**
5. **It creates the questions** in the bank, then the exam with its sections. A section holds either fixed questions or random draws ("draw 5 questions of the subject Cells at each attempt"), never both. With the exam-builder skill, it checks the exam plan with a script first.
6. **It reads the exam back** and gives you a link and a summary: sections, number of questions, time, pass mark, when results show.

The exam is created **unpublished**. Learners see nothing until you publish it.

## Check it before you publish

*An exam built by the assistant, opened in the Exam Studio. Check every question before you publish.*

Open the exam from the link, or from **Exams**, in the Exam Studio:

1. Read every question and its answer. The assistant writes from your notes, but it can still be wrong.
2. Check the points, the time limit and the pass mark.
3. Click **Preview** to sit the exam as a learner would. Nothing is recorded.
4. Publish it in the Studio, or ask the assistant: "Publish the Fractions quiz."

## Dry run first

If you are unsure what a request will do, say "dry run first". The assistant then gets the full result of the change, and nothing is saved: no exam, no questions, no e-mail.

## Undo a change

Every question and exam the assistant creates is listed on the **Changes** tab of **Configuration → MCP Server** for 30 days. Click **Undo**, or ask "undo the exam you just made".

- Undoing a new exam **unpublishes** it; it is not deleted. Delete it yourself in **Exams** if you do not want it.
- Undoing a new question takes it out of use the same way.
- Undo is refused when someone has changed the same item since, so a later change is never lost.

## Question types

The assistant can write single and multiple choice, true/false, short answer (with accepted answers, or a number with a tolerance), essay (with notes for the grader), ordering and matching questions. Maths goes in as LaTeX, for example `\( \frac{3}{4} \)`.

## What it cannot do

These stay manual, in the Exam Studio or the admin:

- Cloze, EMQ, speaking and the visual question types (image choice, hotspot, image marking, range, graph, puzzle). The assistant says so when your material needs them.
- Pictures, listening audio and certificate designs: it cannot upload files.
- Exam parts with passages and part timers, score scales and blueprints.
- Access codes and the rules of a restricted exam (which cohorts, groups or users may take it), pause, cooldown, integrity and full-screen options.

## Related pages

- [Exam Studio](../features/exam-builder.md)
- [Question bank](../features/question-bank.md)
- [Questions from documents](question-bank-from-documents.md)
- [Diagnostic tests](diagnostic-tests.md)
- [Safety and control](safety-and-control.md)
