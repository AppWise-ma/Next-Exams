# Aiken

Aiken is the simplest question format there is: a list of multiple-choice questions in a text file, each with its options and the letter of the right one. Many tools and question banks can save it, and you can type it in any text editor.

For how the preview and duplicates work, see [Import and Export](../features/import-export.md).

---

## Write the file

```text
What is the capital of France?
A. Berlin
B. Paris
C. Madrid
ANSWER: B

Which gas do plants take in?
A) Oxygen
B) Nitrogen
C) Carbon dioxide
ANSWER: C
```

- The question text comes first. It may run over several lines.
- Each option starts with a **capital letter** and a full stop or a bracket: `A.` or `A)`.
- `ANSWER:` names the letter of the right option.
- Leave a **blank line** between questions.
- Save the file as UTF-8 text.

## Import it

1. Open **Configuration → Import** and choose the file, or paste its text into the box. The format is detected as Aiken (by its `ANSWER:` lines).
2. Pick the **subject** the questions go under.
3. Press **Next**, check the preview, then press **Import**.

---

## What you get

- Every question is **multiple choice with one right answer**, worth **1 point**.
- The title is made from the question text.
- Aiken has no categories, feedback or explanations, so **Create a quiz for each category** puts every question in one quiz named after the file, and **Create subjects from categories** files them under the subject you picked.

A question with no `ANSWER:` line or fewer than two options is skipped, and the preview counts it: *N block(s) could not be read and were skipped*. The usual cause is a missing blank line between two questions, or an answer line written `Answer - B`. An `ANSWER:` letter that matches no option shows the question as an **error** in the preview (*MCQ (single) needs exactly one correct option*), and it is not imported.

Need several right answers, feedback or maths? Use [GIFT](gift.md), [Moodle XML](moodle.md) or a [spreadsheet](spreadsheets.md).

---

## See also

- [Import and Export](../features/import-export.md)
- [Spreadsheets (CSV)](spreadsheets.md)
