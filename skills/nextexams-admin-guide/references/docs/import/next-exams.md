# Another Next Exams site

Copy questions from one Next Exams site to another: from a test site to the live one, when you move host, or to share a question bank between two schools.

---

## How to do it

1. On the first site, open **Configuration → Export**, choose **QTI 2.1** and a subject (or *All subjects*), and press **Download**.
2. On the second site, open **Configuration → Import**, pick the subject the questions go under, and choose the downloaded file.
3. Press **Next**, check the preview, then press **Import**.

**Use QTI 2.1.** It carries each question complete, whatever its type.

---

## What comes across

| | QTI 2.1 | CSV |
|---|---|---|
| Every question type | Yes, the visual types and speaking included | All but speaking |
| Title, points, answer key | Yes | Yes |
| Question text and explanation with their formatting, maths and image links | Yes | Plain text only |
| Feedback for each answer | No | Yes |
| Marking rubric | Yes | No |

## What does not come across

- **Subjects.** An export names no subject, so every question goes under the subject you pick on the second site. To keep your subjects, create them on the second site first, then export and import **one subject at a time**, picking the same subject each time. (Choosing a subject exports only the questions filed directly under it.)
- **Tags**, question versions and approval history.
- **Exams and results.** Only bank questions are exported: no exams or their sections, no questions private to one exam, no attempts, results or certificates.
- **Pictures and audio files.** Questions keep their links to `images/com_nextexams/…`. Copy that folder from the first site to the second, with the same folder names, and the pictures appear. A visual question names its picture the same way.

---

## Good to know

- **Importing the same file twice adds nothing**: questions already in the bank are skipped. To bring in corrections instead, choose **Update it from the file** on the preview step (see [Questions already in the bank](../features/import-export.md#questions-already-in-the-bank)).
- The question ids on the second site are new, so links to questions by id (in your own notes or reports) do not carry over.

---

## See also

- [Import and Export](../features/import-export.md): the import steps and duplicates
- [QTI 2.1](qti.md): what the format carries
- [Spreadsheets (CSV)](spreadsheets.md)
