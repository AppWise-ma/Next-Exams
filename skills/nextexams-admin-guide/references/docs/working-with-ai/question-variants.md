# Question variants

Ask an AI assistant such as Claude to write variants of a Next Exams question: parallel versions that test the same thing with other numbers, words or examples. More variants make a bigger pool for random draws, so learners sitting side by side, or taking a retake, get different questions of the same difficulty.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Question bank** at **Read & write**.

## What you can ask

```text
Write 5 variants of question 214 with different numbers. Keep the difficulty.
For each question in the Percentages subject, write 2 parallel versions.
The Chemistry final draws 10 questions from Acids and bases, but the subject has only 12. Write 10 more like them.
Make a harder version (difficulty 4) of each question in this list.
```

## How it works

1. **It reads the original.** The assistant reads the question with its answer key, its subject, difficulty and tags.
2. **It drafts the variants** and shows them to you: the question, the answer, and what changed. For a calculation it works out each new answer; ask it to show the working.
3. **You approve.** Nothing is saved before your go-ahead.
4. **It creates each variant** in the bank, as a new question with the same subject and difficulty. A tag such as `variant-of-214` helps you find them later.

Each variant is an independent question in the bank. Changing one never changes the others.

## Use them in random draws

A section with a draw rule ("draw 3 questions of the subject Percentages, difficulty 2") picks from every published bank question that matches. New variants with the same subject and difficulty join the pool at once, in every exam that draws from it. See [Exam Studio](../features/exam-builder.md).

To see how big a pool is, ask: "How many published questions of difficulty 2 does the Percentages subject have?"

## Check before you use them

- Check each answer, above all for calculations. A wrong key marks right answers wrong.
- Make sure a variant is really parallel: same skill, same difficulty, no hint the original did not give.
- Open a few in **Questions** and preview an exam that draws from the subject.

## Undo and dry run

Every variant the assistant creates is listed on the **Changes** tab of **Configuration → MCP Server** for 30 days. **Undo** unpublishes a variant, so it leaves the pool; it is not deleted. Ask for a "dry run first" to see the result without saving it.

## What it cannot do

- It writes single and multiple choice, true/false, short answer, essay, ordering and matching questions. A variant of a cloze, EMQ, speaking or visual question is made in the question editor.
- It cannot make a variant with a new picture or audio file.

## Related pages

- [Question bank](../features/question-bank.md)
- [Diagnostic tests](diagnostic-tests.md)
- [Weak questions](weak-questions.md)
- [AI Exam Builder](ai-exam-builder.md)
