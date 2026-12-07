# Examples

## Question files

Every file imports into Next Exams (**Configuration → Import**, 6.4 and later) with no warning. Each was checked with the product's own import parser and with `skills/nextexams-question-import/scripts/validate_import.py`.

| File | Format | Holds |
|---|---|---|
| [questions.csv](questions.csv) | CSV | single and multiple choice, true/false, short answer, essay |
| [questions-aiken.txt](questions-aiken.txt) | Aiken | single choice |
| [questions.gift](questions.gift) | GIFT | single and multiple choice, short answer, numeric with a tolerance, true/false, essay |
| [questions-moodle.xml](questions-moodle.xml) | Moodle XML | every type Moodle XML carries into Next Exams: choice, true/false, matching, short answer, numerical, ordering, cloze, essay, in two categories |
| [questions-qti.xml](questions-qti.xml) | QTI 2.1 | choice, multiple choice, true/false, short answer, ordering, matching, essay |
| [questions.json](questions.json) | JSON | `question_create` arguments with maths; `scripts/questions_to_import.py` turns it into Moodle XML or CSV |

## Exams

`exam_create` arguments for the Next Exams MCP server. **The ids are placeholders**: take `subject_id` from `subject_list` and `question_id` from `question_list` on your site, and change the dates.

| File | Pattern |
|---|---|
| [exams/diagnostic-quiz.json](exams/diagnostic-quiz.json) | Diagnostic quiz: three topics, random draws by difficulty, answers shown at once |
| [exams/practice-quiz.json](exams/practice-quiz.json) | Practice quiz: fixed questions, unlimited tries, shuffled |
| [exams/final-exam.json](exams/final-exam.json) | Graded exam: a three-hour window, random multiple-choice part, hand-marked written part, results released on a set date |

Check one before sending it: `python skills/nextexams-exam-builder/scripts/validate_exam.py examples/exams/final-exam.json`.
