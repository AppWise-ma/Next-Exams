# Questions CSV

The columns Next Exams reads from a CSV question file (**Configuration → Import**, Next Exams 6.4 and later). Checked against the import's parser; the other formats (Aiken, GIFT, Moodle XML, QTI 2.x) are described in [the question-import skill](../skills/nextexams-question-import/references/formats.md).

- One question per row. The first row names the columns.
- Comma-separated, UTF-8 (in Excel: **CSV UTF-8 (comma delimited)**). A semicolon-separated file is not read.
- No line break inside a cell.
- Column names can be anything: the **Map fields** step matches each field to a column. A column named exactly like the field is matched for you.

| Field | Required | Meaning |
|---|---|---|
| `question_type` | | `mcq_single` (default), `mcq_multiple`, `true_false`, `short_answer`, `essay`, `ordering`, `matching`, `emq`, `cloze`, `image_choice`, `range`, `hotspot`, `image_marking`, `graph`, `puzzle` |
| `title` | | A short name for the bank. Empty = the first 80 characters of the stem |
| `stem` | yes | The question as learners read it. HTML and maths (`\( ... \)`) allowed. A row without a stem is skipped |
| `points` | | Default 1 |
| `option1` to `option8` | | The choices, in order (the Map fields step offers six) |
| `correct` | | The right choices by letter or number, comma-separated: `B`, `A,C`, `2`. For `true_false`: `A` (or `1`, `T`, `TRUE`) = true |
| `accepted` | | `short_answer`: the accepted answers, separated by `|` |
| `explanation` | | Shown with the answers on the result page |
| `quiz` | | A category path, `/` between levels (`Chemistry/Elements`). The import can make a quiz and subjects from it |
| `options_json` | | JSON list of options, as a Next Exams CSV export writes it |
| `answer_key` | | JSON answer key, as a Next Exams CSV export writes it |

`ordering`, `matching`, `emq`, `cloze` and the visual types need `options_json` and `answer_key`: write them from a Next Exams export, or use Moodle XML for ordering, matching and cloze. Speaking questions cannot come from a CSV file.

A row is refused when its answer is incomplete: `mcq_single` needs exactly one right choice, `mcq_multiple` at least one, `short_answer` at least one accepted answer.

Example: [examples/questions.csv](../examples/questions.csv). Check a file before importing it with `python skills/nextexams-question-import/scripts/validate_import.py questions.csv`.
