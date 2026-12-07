# Next Exams

**Next Exams** is an exam and assessment builder for Joomla. It keeps a question bank of sixteen question types, builds exams in the Exam Studio, runs them for signed-in learners and guests, grades them and issues certificates, all inside your own site.

## What It Does

Joomla has no native way to assess anyone. Sites that need one usually reach for a form extension pressed into service as a quiz, or send learners out to an external testing platform that then owns the questions, the results and the personal data. The first gives you no question bank worth maintaining and no grading beyond a score; the second takes your assessment off your own site entirely.

Next Exams brings the whole assessment lifecycle into Joomla. Authors build a reusable question bank filed against a subject tree, then assemble exams from fixed questions, randomised pools, or a mix of both. Examinees sit the exam in a runner where the clock, the question set and the score all live on the server, so a tampered browser changes nothing — and because the runner is a real HTML form enhanced with JavaScript rather than replaced by it, it still submits with scripting switched off.

After the submit, fourteen of the fifteen question types grade themselves with partial credit; essays queue for a human marker. Results can be released immediately, on a schedule, or by hand, broken down per subject so a learner knows what to revise. Passing can issue a PDF certificate with a public QR verification page. Meanwhile you can watch the room live, see which questions are doing no discriminating work, and push every result out over LTI 1.3, signed webhooks or a token-authenticated JSON API.

An AI assistant such as Claude can work in Next Exams too, through the built-in MCP server: build an exam from your notes, turn a document into questions, propose marks for essays you approve, or write a results report. See [Working with AI](working-with-ai/getting-started.md). Webhooks also feed automation tools such as [n8n](integrations/n8n.md), [Zapier](integrations/zapier.md) and [Make](integrations/make.md).

## Key Concepts

| Term | Meaning |
|---|---|
| **Subject** | A node in a hierarchical tree that questions and exams are filed under. Paths are maintained automatically, so moving a branch re-files everything beneath it. |
| **Question** | One item in the bank, of one of fifteen types. Choice options are stored as rows with stable identifiers; non-tabular grading rules live in a small answer key alongside. |
| **Exam** | A published assessment. Combines fixed questions and pool rules with a time limit, an access rule, a taking mode and a result-release policy. |
| **Pool rule** | An instruction to draw a number of questions at random from a subject or tag. The draw happens once, when an examinee starts. |
| **Attempt** | One person's run at one exam. Holds the frozen question set, the answers, the timing state and the score. |
| **Question set** | The exact paper an examinee received, frozen at start — including the taking mode. Editing the exam afterwards never changes a running attempt. |
| **Access gate** | The rule deciding who may start: open to anyone, a Joomla access level for logged-in users, a shared code, a guest with name and email, or a named allow-list. |
| **Cohort** | A named roster — hand-picked users, a mirrored Joomla user group, or email invitations for people with no account yet. |
| **Role** | A Next Exams permission set granting actions per feature, assigned to Joomla users or groups. Separate from Joomla's own ACL. |
| **App** | One of thirty-two capabilities, twenty-six of them switchable. Turning one off hides its interface and blocks its endpoints without deleting any data. |

## Key Features

- **Authoring:** a fifteen-type question bank, exams built from fixed questions and random pools, and import and export
- **Exam day:** a server-authoritative runner, access gates and live invigilation
- **Afterwards:** automatic grading with partial credit, certificates with QR verification, and item analysis

See the [full feature list](features.md).

## Requirements

| Requirement | Detail |
|---|---|
| **Joomla** | 4.4, 5.x or 6.x |
| **PHP** | 8.1 or later — the bundled libraries set this floor |
| **MySQL / MariaDB** | Required |
| **PostgreSQL** | Not supported — Next Exams ships a MySQL schema only |
| **PHP extension — certificates** | `mbstring`, `dom` and `iconv`, required by the bundled PDF renderer |
| **PHP extension — certificate QR codes** | `gd` recommended; without it the QR falls back to SVG |
| **PHP extension — LTI 1.3** | `openssl`, for the tool's RSA key pair and signed tokens |
| **PHP extension — QTI and Moodle XML import** | `simplexml` |
| **HTTPS** | Strongly recommended — examinee answers and access codes transit every request |

## Support

- **Website:** [nextsoftware.dev](https://nextsoftware.dev/)
- **Email:** support@nextsoftware.dev
- **Licence:** GNU General Public License v2 or later
