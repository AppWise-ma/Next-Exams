---
name: nextexams-question-import
description: Prepare, convert and check question files for the Next Exams import (Joomla exam builder) - CSV, Aiken, GIFT, Moodle XML and QTI 2.x. Use when someone wants to move questions into Next Exams from Moodle, a spreadsheet, a Word document or another quiz tool, asks why an import skipped or refused questions, or wants questions written as an import file.
---

# Import questions into Next Exams

Next Exams imports question files on **Configuration → Import**: choose the file, map the columns (CSV only), preview, import. The preview names each question it will refuse or skip. This skill prepares files that import cleanly and explains what went wrong when one did not.

## Pick the format

| Source | Use |
|---|---|
| Moodle | Moodle XML (export the question bank from Moodle). Keeps categories, feedback, maths, matching, ordering and typed cloze. |
| Excel, Google Sheets | CSV UTF-8, comma-separated, one question per row. Best for choice, true/false, short answer and essay. |
| A Word document or plain text | Write it as Moodle XML with `scripts/questions_to_import.py` (below), or as Aiken for single-answer choice questions only. |
| Another Next Exams site | Next Exams QTI export: the only format that carries every type, including speaking and the visual types. |
| Another tool that exports QTI 2.x | QTI. QTI 1.2 is not read. |
| GIFT | Works for simple questions. Avoid it for maths: GIFT escapes (`\=`, `\{` ...) are not read. |

What each format can carry, field by field, and every refusal message: [references/formats.md](references/formats.md).

## Check a file before importing

```bash
python scripts/validate_import.py questions.xml
python scripts/validate_import.py questions.csv --map mapping.json   # CSV with your own column names
python scripts/validate_import.py questions.txt --format gift         # force the format
python scripts/validate_import.py questions.gift --json               # machine-readable
```

It reads the file the way Next Exams does (the parsers are ported from the product and give the same result on the example files) and lists each question with its type, title, category and any refusal, then the skip warnings. Exit code 1 means something would be refused or skipped. For a CSV whose headers are not the field names, `mapping.json` maps field to column, as on the Map fields step: `{"stem": "Question", "correct": "Answer", "option1": "A"}`.

## Write questions as an import file

When you write or convert questions yourself, write them as JSON in the shape of the MCP tool `question_create` ([references/question-create.schema.json](references/question-create.schema.json)), with an optional `category` path, then:

```bash
python scripts/questions_to_import.py questions.json -o questions.xml           # Moodle XML, every type below
python scripts/questions_to_import.py questions.json -o questions.csv --to csv  # CSV, simple types only
python scripts/validate_import.py questions.xml
```

Types: `mcq_single`, `mcq_multiple`, `true_false`, `short_answer` (with `numeric`, `tolerance`), `essay`, `ordering`, `matching`. Example: [examples/questions.json](examples/questions.json).

Rules when converting someone's questions:

1. Keep the wording and the answer as written. Never invent an answer: list the questions whose answer is missing or unclear and ask.
2. Keep maths as `\( ... \)` or `\[ ... \]`; Moodle XML keeps it intact.
3. Put a category path per topic (`Biology/Cells`); the import can make subjects and quizzes from it.
4. Run the validator, fix what it reports, and only then hand over the file.

With a Next Exams MCP connection and a few dozen questions, `question_create` per question is an alternative (see `nextexams-mcp-workflows`). For more, a file and the import screen are faster and give a preview.

## When an import went wrong

| Symptom | Cause |
|---|---|
| "Nothing could be read as ..." | Wrong format picked, or the file is not that format. Run the validator. |
| A CSV reads one column | Semicolon-separated. Save as CSV UTF-8 (comma delimited). |
| Odd characters (Ã©) | Not UTF-8. Save as UTF-8. |
| GIFT maths broken | GIFT escapes are not read. Use Moodle XML. |
| Moodle questions missing | Unsupported types (drag and drop, select missing words, calculated, description) are skipped with a warning; a question with empty text is skipped silently. |
| "QTI 1.2 files are not supported" | Export QTI 2.1 from the source, or Moodle XML. |
| Speaking or visual questions missing | They come only from a Next Exams QTI export (visual types also from its CSV export). |
| Questions came in twice | The import chose "Add it again as a new question" for questions already in the bank. The default, "Skip it", adds nothing on a second import. |

The product pages on importing are in [references/docs/](references/docs/): [import and export](references/docs/features/import-export.md), [spreadsheets](references/docs/import/spreadsheets.md), [Aiken](references/docs/import/aiken.md), [GIFT](references/docs/import/gift.md), [Moodle](references/docs/import/moodle.md), [QTI](references/docs/import/qti.md), [between Next Exams sites](references/docs/import/next-exams.md), [maths](references/docs/features/mathematics.md).

## Files

- [scripts/validate_import.py](scripts/validate_import.py), [scripts/questions_to_import.py](scripts/questions_to_import.py): Python 3, standard library only.
- [examples/](examples/): one file per format, all importing without warnings.
- [references/formats.md](references/formats.md), [references/question-create.schema.json](references/question-create.schema.json), [references/docs/](references/docs/).
