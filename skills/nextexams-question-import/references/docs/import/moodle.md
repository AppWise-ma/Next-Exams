# Moodle (XML)

Bring a Moodle question bank into Next Exams with its categories, answer feedback and maths. Moodle XML is the best route out of Moodle: it carries more than GIFT and Aiken, and Moodle writes it for a whole category tree at once.

For how the preview, duplicates, quizzes and subjects work, see [Import and Export](../features/import-export.md).

---

## Export from Moodle

1. In your Moodle course, open **Question bank → Export**.
2. Choose **Moodle XML format**.
3. Pick the category to export. Its sub-categories come with it.
4. Leave **Write category to file** ticked, so each question keeps its category. Next Exams reads it to make quizzes or subjects.
5. Press **Export questions to file** and save the `.xml` file.

## Import into Next Exams

1. Open **Configuration → Import** and choose the `.xml` file. The format is detected as Moodle XML.
2. To file the questions under subjects that follow your Moodle categories, tick **Create subjects from categories**.
3. Press **Next**. The preview lists each question with its type and category, and names any question it cannot import.
4. To also get one quiz per category, tick **Create a quiz for each category**, then press **Import**.

---

## What comes across

| Moodle question type | Becomes |
|---|---|
| Multiple choice, one answer | Multiple choice (single answer) |
| Multiple choice, several answers | Multiple choice (multiple answers) |
| True/False | True / false |
| Short answer | Short answer, with every answer that has a positive grade accepted |
| Numerical | Short answer, numeric, with the answer's tolerance |
| Essay | Essay, marked by hand |
| Matching | Matching, each pair marked on its own (partial credit) |
| Ordering | Ordering, in the order Moodle marks as correct. Partial credit unless Moodle grades it *all or nothing* |
| Embedded answers (Cloze) | Fill in the blanks, when every gap is typed: short answer (`SHORTANSWER`, `SA`, `MW`; `_C` keeps letter case) or numerical without a tolerance (`NUMERICAL`, `NM`). Each gap accepts its 100% answers, and is marked on its own |

With each question come:

- its **name** (the question's title) and **question text**, with its formatting;
- its **default mark** (the question's points);
- its **general feedback** (the explanation shown on the result page);
- the **feedback of each answer**, shown when a learner chooses it;
- its **category**, for quizzes and subjects;
- its **tags**, so [draw rules](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder) can pick by tag;
- its **Shuffle the choices?** setting: a question Moodle keeps in order keeps its order in Next Exams too;
- **maths**: `\( … \)`, `\[ … \]` and `$$ … $$` are kept and typeset with KaTeX, a `<` or `>` inside a formula included. See [Mathematics (LaTeX)](../features/mathematics.md).

## What does not come across

- **Other question types** are skipped, and the preview names each one with the reason:
  - calculated questions and other types Next Exams has no match for: *Unsupported Moodle type "calculated" (…) — skipped*;
  - **Select missing words** and **Drag and drop into text**, where the learner picks words from a list: Next Exams blanks are typed, so they are skipped;
  - **Drag and drop onto image** and **Drag and drop markers**: rebuild them as a hotspot or image question;
  - an embedded-answers (Cloze) question with a drop-down or multiple-choice gap, or a numerical gap with a tolerance, with the reason;
  - a matching question with fewer than two pairs, or an ordering question with fewer than two items.
- **Description** items are text between questions, not questions: they are left out, and the preview says so.
- **Extra answers of a matching question** (Moodle's distractors, an answer with no question) are left out: a Next Exams matching question offers only the answers of its pairs.
- **Pictures inside the file** are not imported. A question whose text shows an image from Moodle keeps a link that no longer works: upload the picture to the Next Exams media library and insert it again in the question editor.
- **Answer weights.** Every answer with a positive grade counts as a correct answer. Scoring follows the question's own partial-credit setting in Next Exams, not Moodle's percentages.
- **Short-answer case sensitivity** is not read: imported short answers ignore letter case, the Next Exams default. Change it in the question editor where case matters.

---

## Good to know

- **Importing the same file twice adds nothing**: questions already in the bank are skipped. After correcting questions in Moodle, export them again and choose **Update it from the file**, by question text or by question name (see [Questions already in the bank](../features/import-export.md#questions-already-in-the-bank)).
- **A quiz per chapter that draws from each topic**: tick **Create subjects from categories** and **Create a quiz for each category**, choose **Parent category** and **Draw at random from each category** (see [A quiz for each category](../features/import-export.md#a-quiz-for-each-category)).
- **A bank imported earlier without subjects** can be sorted into subjects afterwards: import the same file again with **Create subjects from categories** ticked. The duplicates are filed under their categories.
- A category name with a slash in it, which Moodle writes as `//` (`Speed//time`), stays one name.
- Moodle's `$course$/top/` and other context prefixes are left out of the category path.

---

## Export to Moodle

Next Exams writes Moodle XML too: **Configuration → Export**, format **Moodle XML**. Multiple choice, true/false, short answer and essay go across. A speaking question goes as an essay. Other types are left out, and a comment at the end of the file says how many. In Moodle, use **Question bank → Import → Moodle XML format**.

---

## See also

- [Import and Export](../features/import-export.md): the import steps, quizzes and subjects from categories
- [GIFT](gift.md): Moodle's text format
- [Mathematics (LaTeX)](../features/mathematics.md)
