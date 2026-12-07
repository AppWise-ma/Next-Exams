# What the Next Exams import reads

This is how **Configuration → Import** in Next Exams 6.4 and later reads each format, checked against its parser. `scripts/validate_import.py` applies the same rules. The product's own pages for each format are in [docs/import/](docs/import/).

The format is detected from the content: XML with `assessmentItem` (or `questestinterop`, `imsqti`) is QTI, other XML is Moodle XML; a line starting `ANSWER:` is Aiken; `{...=...}` or `::` is GIFT; a `.csv` name or a comma is CSV. The import screen lets the person pick the format too.

Every format: UTF-8; one question = one bank question; a category path (`Biology/Cells`) becomes the question's quiz and, when the person ticks "Create subjects from categories", its subjects. The preview refuses a question that has no stem or an incomplete answer key (messages below), and the person chooses what to do with questions already in the bank.

## CSV

One question per row; the first row names the columns. Comma-separated only (a semicolon file is not read); no line break inside a cell. Columns are matched to fields on the **Map fields** step; a column named like the field is matched automatically.

| Field | Meaning |
|---|---|
| `question_type` | `mcq_single` (default), `mcq_multiple`, `true_false`, `short_answer`, `essay`, `ordering`, `matching`, `emq`, `cloze` and the visual types |
| `title` | Bank name; empty = the first 80 characters of the stem |
| `stem` | The question. Required: a row without it is skipped |
| `points` | Default 1 |
| `option1` ... `option8` | Choices (the mapping screen offers 6) |
| `correct` | The right choices as letters or numbers, comma-separated: `B`, `A,C`, `2` |
| `accepted` | short_answer: accepted answers separated by `|` |
| `explanation` | Shown with the answers |
| `quiz` | Category path, `/` between levels |
| `options_json`, `answer_key` | JSON, as a Next Exams CSV export writes them; needed for ordering, matching, EMQ, cloze and the visual types |

`true_false`: `correct` = `A` (or `1`, `T`, `TRUE`) for true, anything else for false; with options, the text of the first correct option decides (contains "true" or "yes").

Example: [../examples/questions.csv](../examples/questions.csv). Column reference for a spreadsheet: [docs/import/spreadsheets.md](docs/import/spreadsheets.md).

## Aiken

Blocks separated by a blank line: the question (one or more lines), choices `A.` or `A)`, then `ANSWER: B`. Every question becomes `mcq_single` worth 1 point. A block with no question, fewer than 2 choices or no `ANSWER:` is skipped and counted; a block of fewer than 3 lines is ignored. Example: [../examples/questions-aiken.txt](../examples/questions-aiken.txt).

## GIFT

Blocks separated by a blank line; `//` lines are comments; `$CATEGORY: path` sets the category of the blocks after it. `::Title::` is optional.

| Answer part | Becomes |
|---|---|
| `{=right ~wrong ~wrong}` | `mcq_single`; with two or more `=`, `mcq_multiple`. `#text` after a choice is its feedback; `%50%` weights are dropped |
| `{=answer =other}` (no `~`) | `short_answer` with those accepted answers |
| `{T}` `{TRUE}` `{F}` `{FALSE}` | `true_false` |
| `{#3.14:0.01}` | numeric `short_answer` with a tolerance; any other numeric form is skipped |
| `{}` | `essay` |
| `{=a -> 1 ...}` | matching: not read, skipped with a warning |

GIFT escapes (`\=`, `\~`, `\{`, `\}`, `\#`) are not read: maths containing those characters imports wrongly. Use Moodle XML for maths. Example: [../examples/questions.gift](../examples/questions.gift).

## Moodle XML

The file Moodle's question bank exports. Read types:

| Moodle type | Becomes |
|---|---|
| `multichoice` | `mcq_single` (`<single>true</single>` and at most one right answer) or `mcq_multiple`; a positive fraction is right; per-answer feedback kept |
| `truefalse` | `true_false` |
| `shortanswer`, `numerical` | `short_answer` (answers with a positive fraction); numerical is compared as a number |
| `essay` | `essay` |
| `matching` | `matching` (at least two pairs) |
| `ordering` | `ordering`, in the order of the answers' fractions |
| `cloze` | `cloze`, when every gap is typed (`SHORTANSWER`/`SA`/`MW`, their `_C` forms, or `NUMERICAL`/`NM` with no tolerance) |
| `category` | sets the category of the questions after it |

Skipped with a warning: `description`, `gapselect`, `ddwtos`, `ddimageortext`, `ddmarker`, cloze with a list gap (`MULTICHOICE`) or a numerical tolerance, and any other type ("Unsupported Moodle type"). A question with an empty question text is skipped silently. `<defaultgrade>` gives the points, `<generalfeedback>` the explanation, `<tags>` the tags. Example: [../examples/questions-moodle.xml](../examples/questions-moodle.xml).

## QTI 2.x

`assessmentItem` elements at any depth (one item per file, or many in one file). QTI 1.2 (`questestinterop`) is not read. The stem is the element with class `nx-stem`, else the first `<prompt>`, else the item body's text. Interactions, in this order:

| Interaction | Becomes |
|---|---|
| `orderInteraction` | `ordering` (order from `correctResponse`) |
| `matchInteraction` | `matching` (pairs from `correctResponse`) |
| `textEntryInteraction` | one entry and no `[[1]]` marker: `short_answer` (accepted = correct response + mapping keys; numeric for `float`/`integer`); else `cloze` |
| two or more `choiceInteraction` | `emq` |
| `choiceInteraction` | `true_false` for two choices "True"/"False", else `mcq_single`, or `mcq_multiple` when `maxChoices` is not 1 or several are correct |
| `extendedTextInteraction` | `essay` |
| `uploadInteraction` for audio | `speaking` |

Other interactions are skipped with a warning. Every item is worth 1 point. A Next Exams QTI export also carries an `nxMeta` block with the exact answer key, which the import prefers: it is the only way to move speaking and visual questions between sites. Example: [../examples/questions-qti.xml](../examples/questions-qti.xml).

## Refusal messages

| Message | Fix |
|---|---|
| MCQ (single) needs exactly one correct option. | Mark exactly one choice right, or make it `mcq_multiple` |
| MCQ (multiple) needs at least one correct option. | Mark the right choices |
| Short answer needs at least one accepted answer. | Fill `accepted` (CSV) or the `=` answers (GIFT) |
| Ordering needs at least two items. | |
| Matching needs at least two complete pairs. | Every prompt needs its match |
| EMQ needs at least two options. / EMQ needs at least one stem. | |
| Cloze needs at least one blank. | |
| This question type needs its answer key ... | Visual types come only from a Next Exams CSV or QTI export |
| Unknown question type "x". | Use a type name from the CSV table |
| Missing stem. | |

Speaking questions come only from QTI; from other formats they are skipped with a count.
