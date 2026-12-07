# Questions from documents

Turn a Word document, a PDF, an old exam paper, a Moodle export or a spreadsheet into a Next Exams question bank with an AI assistant such as Claude. The assistant reads the questions and answers as written, and either adds them to the bank directly or writes an import file that you check and import yourself.

> **What you need**
>
> - For a file you import: the **nextexams-question-import** [skill](../agent-skills.md). No MCP connection is needed.
> - To add questions directly: the MCP server connected (see [Get started](getting-started.md)) and a key with **Question bank** at **Read & write**.
> - Python 3 on the computer where the assistant runs, for the skill's scripts.

## What you can ask

```text
Turn this Word document of questions into a file I can import into Next Exams.
Here is last year's paper as a PDF. Make an import file, one category per section.
Convert this spreadsheet of questions (columns Question, A, B, C, D, Answer) for the import.
Why did my Moodle import skip 12 questions? Here is the file.
Add these 20 questions I pasted below to the bank, under the subject Algebra.
```

## Two ways in

| Way | Best for | How |
|---|---|---|
| **An import file** | More than about 50 questions, or a file you want to keep | The skill writes a Moodle XML (or CSV) file and checks it; you import it on **Configuration → Import**, with a preview |
| **Straight into the bank** | A few dozen pasted questions | The assistant creates each question through the MCP server, after you approve the list |

## Way 1: an import file, checked first

1. Give the assistant the document and say what you want: "Turn this into a Next Exams import file."
2. It reads each question and its answer **as written**. It never invents an answer: it lists the questions whose answer is missing or unclear, and asks you.
3. It writes the questions as a Moodle XML file with the skill's converter (`questions_to_import.py`). Moodle XML carries every type it can write, keeps maths intact, and gives each topic a category such as `Biology/Cells`.
4. It runs the skill's checker (`validate_import.py`), which reads the file the way Next Exams does and lists anything that would be refused or skipped. It fixes those and hands you the file.
5. In Next Exams, open **Configuration → Import**, choose the file and the format, and look at the **Preview**. It names each question it will refuse or skip.
6. Import. The categories can become subjects, and quizzes if you ask.

Already have a file that did not import well? Give it to the assistant with the question "why were questions skipped?". The checker gives the same reasons as the import.

*The import screen in Next Exams. The preview shows every question before anything is saved.*

### Which source works best

| Your questions are in | The assistant uses |
|---|---|
| Moodle | Moodle XML, exported from Moodle's question bank. Import it directly; the assistant can check it first |
| Excel or Google Sheets | CSV UTF-8, one question per row, for choice, true/false, short answer and essay |
| A Word document, a PDF or plain text | Moodle XML written by the converter |
| Another Next Exams site | Its QTI export, the only format that carries every question type |

The format details are on [Import and export](../features/import-export.md) and the pages under **Import questions** in Integrations, such as [Moodle](../import/moodle.md) and [Spreadsheets](../import/spreadsheets.md).

## Way 2: straight into the bank

1. Paste the questions and say where they go: "Add these to the bank under Algebra."
2. The assistant maps each question to a type, checks the bank for questions that are already there, and shows you the list: type, question, answer.
3. After your go-ahead, it creates each question.

Many AI tools show the server's prompt **Import questions from text** as a command for this.

## Check before you use them

- Read the list the assistant shows you before you say go. The answer of each question is what grading will use.
- After an import, open **Questions** and filter by subject to look through what came in.
- Questions the assistant creates are in the bank, published. To take one out of use, retire it in **Questions**, or ask the assistant to undo the change.

## Undo and dry run

Questions created through the MCP server are listed on the **Changes** tab of **Configuration → MCP Server** for 30 days, with **Undo** (an undone question is unpublished, not deleted). Ask for a "dry run first" to see the result without saving. An import file has no undo; its preview is your check.

## What it cannot do

- Through the MCP server it creates single and multiple choice, true/false, short answer, essay, ordering and matching questions. Cloze, EMQ, speaking and visual questions are made in the question editor.
- It cannot upload pictures or audio. A question that needs a picture gets it in the question editor.
- It does not read scanned handwriting reliably. Check those questions word by word.

## Related pages

- [Import and export](../features/import-export.md)
- [Question bank](../features/question-bank.md)
- [Mathematics (LaTeX)](../features/mathematics.md)
- [Question variants](question-variants.md)
- [Agent Skills](../agent-skills.md)
