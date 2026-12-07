# Spreadsheets (CSV)

Keep your questions in Excel, Google Sheets or another system that saves CSV? Any CSV file with one question per row can be imported. You tell Next Exams which column holds what.

For how the preview, duplicates, quizzes and subjects work, see [Import and Export](../features/import-export.md).

---

## Prepare the file

| Type | Question | Points | Answer | A | B | C | D | Topic |
|---|---|---|---|---|---|---|---|---|
| mcq_single | What is the chemical symbol for sodium? | 1 | B | So | Na | Sd | S | Chemistry/Elements |
| mcq_multiple | Which of these are noble gases? | 2 | A,C | Neon | Nitrogen | Argon | Oxygen | Chemistry/Elements |
| true_false | Water boils at 100 °C at sea level. | 1 | A | True | False | | | Chemistry/Basics |
| short_answer | Name the lightest element. | 1 | | | | | | Chemistry/Elements |

- The **first row holds the column names**. They can be anything; you match them on the next step.
- **One question per row**, and no line break inside a cell.
- Save as **CSV UTF-8 (comma delimited)**. In Excel: *File → Save As → CSV UTF-8*. A file separated by semicolons, which Excel saves in some languages, is not read.

## Import it

1. Open **Configuration → Import** and choose the `.csv` file. Press **Next**.
2. **Map fields**: for each Next Exams field, pick the column that holds it. A column whose name is already the field's name (`stem`, `correct`, `option1` …) is matched for you.
3. Press **Preview**, check the questions, then press **Import**.

---

## The fields

| Field | What to put in it |
|---|---|
| `stem` | The question text. **Required**: a row without it is skipped |
| `question_type` | `mcq_single`, `mcq_multiple`, `true_false`, `short_answer` or `essay`. Empty means `mcq_single` |
| `title` | The question's title. Empty: made from the question text |
| `points` | The question's points. Empty: 1 |
| `option1` … `option6` | The choices of a multiple-choice question |
| `correct` | Which options are right, by letter or number: `B`, `A,C` or `2`. For true/false, `A`, `T` or `TRUE` is True |
| `accepted` | The accepted answers of a short answer, separated by `\|`: `Hydrogen\|H` |
| `explanation` | Shown on the result page after the answer |
| `quiz` | The category path, with `/` between levels: `Chemistry/Elements`. Used by **Create a quiz for each category** and **Create subjects from categories** |

For the short answer in the example, fill `accepted` with `Hydrogen|H`.

Ordering, matching, extended matching, cloze and the visual types need more than these columns. Write them in the question bank, or bring them from [another Next Exams site](next-exams.md) or a [QTI file](qti.md). Speaking questions are skipped in a CSV import, and counted.

---

## Good to know

- **The CSV export of Next Exams comes back in unchanged.** It has two extra columns, `options_json` and `answer_key`, that carry every type's options and key; they are read when present, so you do not map them.
- **The preview marks every problem** before anything is saved: *MCQ (single) needs exactly one correct option*, *Short answer needs at least one accepted answer*, *Missing stem*.
- **Importing the same file twice adds nothing**: questions already in the bank are skipped. To bring in corrections instead, choose **Update it from the file** on the preview step (see [Questions already in the bank](../features/import-export.md#questions-already-in-the-bank)).
- Maths written in a cell, such as `\(x^{-1}\)`, is kept and typeset. The CSV **export** of Next Exams writes the question text and explanation without their formatting or pictures; to keep those, move questions with [QTI](qti.md).

---

## See also

- [Import and Export](../features/import-export.md)
- [Aiken](aiken.md): plain-text multiple choice
- [Another Next Exams site](next-exams.md)
