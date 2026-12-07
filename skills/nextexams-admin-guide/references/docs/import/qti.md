# QTI 2.1

QTI (Question and Test Interoperability) is the standard format for moving questions between assessment systems. Next Exams reads QTI 2.1 question items, and writes QTI 2.1 that keeps every Next Exams question type.

For how the preview and duplicates work, see [Import and Export](../features/import-export.md).

---

## Import a QTI file

1. Export the questions from the other system as **QTI 2.1** (or 2.2). Save the XML file of the questions; if the system gives you a `.zip` package, unzip it and use the XML file that holds the `assessmentItem` elements.
2. Open **Configuration → Import** and choose the file. The format is detected as QTI.
3. Pick the **subject** the questions go under.
4. Press **Next**, check the preview, then press **Import**.

A file can hold one `assessmentItem` or many, at any depth.

---

## What comes across

Next Exams reads the QTI structure itself:

| QTI structure | Becomes |
|---|---|
| Choice interaction | Multiple choice, single or multiple |
| Choice interaction with two choices called True and False | True / false |
| Order interaction | Ordering |
| Match interaction | Matching |
| One text-entry gap | Short answer |
| A float base type | Numeric short answer |
| Several text-entry gaps in one body | Cloze |
| Several choice interactions sharing one option list | Extended matching |
| Extended text interaction | Essay |
| Upload interaction asking for audio | Speaking question, with the default timings |
| A response-processing mapping | Proportional partial credit |

From a third-party system, each question's **text** and **answers** come across, worth **1 point** each.

## What does not come across

- **QTI 1.2 files** (`questestinterop`, the older format some LMSs still export) are not read. The preview says so: *No QTI 2.x question (assessmentItem) found*. Export as QTI 2.1 if the system offers it.
- **Interactions with no Next Exams type** (hotspots, sliders, uploads of files other than audio and the like from another system) are skipped and named in the preview: *QTI item "…": unsupported interaction — skipped*.
- **Pictures and other media** packaged beside the XML are not imported. Upload them to the media library and insert them in the question editor.
- **Categories**: a QTI file carries none, so all questions go under the subject you pick, and **Create a quiz for each category** makes one quiz named after the file.

---

## From one Next Exams site to another

A QTI file exported by Next Exams also carries each question's full Next Exams settings in a small extra element of its own. Next Exams reads it first, so the question comes back **exactly as it was**: its type (every type, the visual types and speaking included), answer key, points, explanation, formatting and marking rubric. Another QTI system ignores that element and reads the standard QTI part.

See [Another Next Exams site](next-exams.md) for the whole move.

---

## See also

- [Import and Export](../features/import-export.md)
- [Another Next Exams site](next-exams.md)
- [Moodle (XML)](moodle.md)
