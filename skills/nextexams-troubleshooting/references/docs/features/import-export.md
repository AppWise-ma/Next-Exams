# Import and Export

Bring questions into the bank from Moodle, another LMS, a spreadsheet or another Next Exams site, and take them out again. Every import shows a preview of what will be created before anything is saved.

---

## Where your questions come from

Each source has its own page: which file to export there, what comes across and what does not.

| Coming from | Format | Guide |
|---|---|---|
| Moodle | Moodle XML | [Moodle (XML)](https://www.nextsoftware.dev/documentation/next-exams/import/moodle) |
| Moodle, or a text file you write by hand | GIFT | [GIFT](https://www.nextsoftware.dev/documentation/next-exams/import/gift) |
| A plain list of multiple-choice questions | Aiken | [Aiken](https://www.nextsoftware.dev/documentation/next-exams/import/aiken) |
| An LMS or authoring tool that exports QTI 2.1 | QTI 2.1 | [QTI 2.1](https://www.nextsoftware.dev/documentation/next-exams/import/qti) |
| Another Next Exams site | QTI 2.1 or CSV | [Another Next Exams site](https://www.nextsoftware.dev/documentation/next-exams/import/next-exams) |
| Excel, Google Sheets or another system | CSV | [Spreadsheets (CSV)](https://www.nextsoftware.dev/documentation/next-exams/import/spreadsheets) |

---

## Importing

Open **Configuration → Import**. The import runs in steps, so nothing is written on a guess.

1. **Upload**: choose the file, or paste its content into the box. The format is detected; you can also pick it.
2. **Map fields** (CSV only): tell Next Exams which of your columns holds what.
3. **Preview**: every question is read and checked. You see each one with its type, category and status, and a warning for anything in the file that was skipped. The status says what the import will do: *New*, *In the bank: skip*, *In the bank: update*, *In the bank: add a copy*, *Name matches several* or *Error* (with the reason). A question learners have already answered is marked *answered*.
4. **Done**: the questions are saved and counted: created, updated, new versions, already up to date, skipped. Questions that need a look are listed by row.

Imported questions are saved through the same code as a question typed in by hand, so the same checks apply. A question that would be invalid is shown as an error at preview instead of being saved broken.

### Questions already in the bank

Importing a file again, for example after correcting it in Moodle, finds the questions the bank already holds. The preview step decides what happens to them, and the preview is worked out again each time you change a choice.

**If a question is already in the bank:**

| Choice | What happens |
|---|---|
| Skip it (keep the bank's question) | The default. Nothing in the bank changes, so importing the same file twice adds nothing |
| Update it from the file | The bank question takes the file's text, answer options, feedback, explanation and points. Tags in the file are added to its tags; its subject, difficulty and status stay. Exams that use it keep it. A question that is already the same as the file is not touched |
| Add it again as a new question | Every question in the file is created, even if the bank has it already |

**Find it by:**

- **Question text** (the default): a bank question of the same type with the same text. Tags, letter case and spacing are ignored.
- **Question name, in the same subject**: the question's name (its title), looked for only in the subject the question is filed under, so update a question whose wording you have changed. Names are often reused ("Q1", "Question 2"): a name that matches more than one question is left alone, neither updated nor added, and listed. Check the preview before you import.

**If learners have answered it and the answer changes** (with *Update it from the file*):

| Choice | What happens |
|---|---|
| Update the wording, keep the answer | The default. The wording, explanation and feedback are updated, but a changed correct answer is **not** applied, so no past result is marked again. These questions are listed after the import; to change their answer, save a [new version](https://www.nextsoftware.dev/documentation/next-exams/features/question-bank) in the question bank |
| Create a new version of the question | A new version takes the file's answer and replaces the old one in every exam that uses it. Attempts already made keep the old version and their marks; new attempts use the new answer. Draw rules use only the newest version |

A question whose answer stays the same is simply updated, answered or not.

Questions private to one exam never count: only the question bank does.

### A quiz for each category

Tick **Create a quiz for each category** on the preview step to turn the file's categories into quizzes as well as bank questions. The category comes from a Moodle XML `<question type="category">` entry, a GIFT `$CATEGORY:` line, or a CSV `quiz` column.

| One quiz per | What you get |
|---|---|
| Category (the deepest level) | One quiz for each category the file uses. `…/Matrices/3 x 3 determinants` becomes a quiz called "3 x 3 determinants" |
| Parent category | The level above, so the sub-categories of a chapter join one quiz. `…/Matrices/3 x 3 determinants` and `…/Matrices/Orders` both go into "Matrices" |
| File | One quiz holding every question, named after the file |

- Each quiz is created **unpublished**, with its questions in file order. Open it in the Exam Studio, check it, then publish it. The import result links to each quiz.
- **Quiz mode** sets each quiz to *Practice* (feedback after each answer, no time limit) or *Exam* (results at the end).
- A question that is already in the bank still joins its quiz: skipped, as the bank's question; updated, as the updated question or its new version. So importing the same file again with the option ticked builds the quizzes without duplicating questions. A name that matches several questions joins no quiz.
- Questions with no category go into a quiz named after the file.
- Creating quizzes needs the right to create exams as well as questions. Without it the import is refused before anything is written.

**Questions in each quiz** decides what a quiz holds:

| Choice | What you get |
|---|---|
| The imported questions, in file order | The default. Every learner gets the same questions |
| Draw at random from each category | One [draw rule](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder) per category (subject), in file order. Every attempt draws **Questions per category** questions at random from each one (1 to 50), never the same question twice |

Drawing suits a bank organised as chapter › topic: choose **One quiz per: Parent category**, and each chapter becomes one quiz drawing, say, 3 questions from each of its topics, so every attempt is a different paper covering every topic. A draw rule picks from a subject, so this needs **Create subjects from categories** (the preview offers to turn it on). A rule draws from the whole subject, not only from this file's questions; a topic holding fewer questions than asked gives what it has, and the import result says which.

### Subjects from categories

Tick **Create subjects from categories** on the first step to file every question under a [subject](https://www.nextsoftware.dev/documentation/next-exams/features/question-bank#subjects) built from its category path. A Moodle course tree such as `Further Maths/Module 1/Matrices/Determinants` becomes four nested subjects, and each question lands in the deepest one, so results and the question bank break down by topic.

- **Existing subjects are reused.** Each level is looked up by its title among the subjects already under its parent, in any letter case. Only what is missing is created, with the right parent. Importing the same file again creates no subject twice.
- **The preview lists the subjects that will be created** before anything is written, and shows each question's category.
- **The subject picked on the first step becomes the parent** of the new tree (its label changes to *Create the subjects under*). Leave it at *(top level)* to start the tree at the top. Questions without a category are filed under that subject.
- **Questions already in the bank are filed too.** A skipped or updated question that has no subject yet is filed under its category's subject. A question you have already filed elsewhere is never moved. So a bank imported earlier with *Subject: (none)* is sorted into the tree by importing the same file again with the box ticked.
- A Moodle category name holding a slash, written `//` in the file (`Speed//time`), becomes one subject called `Speed/time`.
- Creating subjects needs the right to create subjects as well as questions. Without it the import is refused before anything is written.
- It works together with **Create a quiz for each category**: tick both to get the subjects and the quizzes from one import.

Without either option, every imported question goes under the subject chosen on the first step.

---

## Exporting

Open **Configuration → Export**, choose a format and a subject (or *All subjects*), and press **Download**.

| Format | Use it for |
|---|---|
| QTI 2.1 | Another Next Exams site (every question type comes back complete) or another QTI-aware system |
| CSV | A spreadsheet, a backup you can read, or another Next Exams site |
| Moodle XML | Moodle. Multiple choice, true/false, short answer and essay go across; other types are left out and counted in a comment at the end of the file |

- Choosing a subject exports the questions filed directly under it, not those of its sub-subjects.
- Only bank questions are exported, not questions private to one exam.
- Export is also how you **back up the bank** before a bulk edit or a large import.

> **Warning:** uninstalling Next Exams drops its database tables, taking every question with them. If you are about to uninstall, export first.

---

## Access control

| Action | Required permission |
|---|---|
| Import questions | `questions`: **create** (and `questions`: **edit** to update bank questions, `exams`: **create** for quizzes, `subjects`: **create** for subjects) |
| Export questions | `questions`: **view**, plus **create** or **edit** on questions, or **export** on reports |

Import and export is a switchable app. Turning it off removes both pages and their endpoints; the question bank itself is untouched.

---

## See also

- [Question Bank](https://www.nextsoftware.dev/documentation/next-exams/features/question-bank)
- [Exam Studio](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder)
- [Mathematics (LaTeX)](https://www.nextsoftware.dev/documentation/next-exams/features/mathematics)
- [App Manager](../configuration/app-manager.md)
