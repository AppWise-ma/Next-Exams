# My Progress and Learner History

Learners who sign in on your site can see their own history: every attempt, the score by subject for each one, and their progress by subject across all their results. A visitor who sat an exam as a guest keeps that result when they sign in to your site in the same browser.

This page covers the learner side. To set up the pages, see [Site menu items and modules](../configuration/site-modules.md).

---

## A members page

A typical "My Assessments" area for a members site is two menu items in the members menu:

| Menu item type | What the learner sees |
|---|---|
| **NextExams - My Attempts** | Every attempt they made: the exam, its status, the score and a link to the result. Under each released attempt that spans two or more subjects, a **Score by subject** link opens that attempt's breakdown |
| **NextExams - My Progress by Subject** | One table of every subject they were tested on, across all their released results (below) |

Both pages send a visitor who is not signed in to the login page and bring them back afterwards. Search engines never index them.

For a sidebar or a dashboard position, use the **My Results** module instead: it lists the latest results in a small space. The menu items are the full pages.

---

## My progress by subject

| Column | What it means |
|---|---|
| Subject | The subject of the questions. Two subjects with the same name show their parent too ("Chapter 2 › Exercises") |
| Latest | The learner's most recent score in that subject |
| Best | Their best score in that subject in any one attempt |
| All attempts | Points earned over points available, across every attempt that tested the subject |
| Attempts | How many attempts tested the subject |

The table is sorted by the latest score, weakest first. A subject is marked **Needs review** when its **latest** score is below the pass mark of the exam it was taken in, so a learner who has since improved no longer sees the flag. A line below the table names the subjects to revise.

**What counts:** only attempts that are fully marked and whose results are released by their exam's [release policy](grading-and-results.md#result-release). An attempt still waiting for a release, or for an essay to be marked, does not appear until it is. Questions with no subject are left out.

The page uses the same rules as the per-attempt [Score by subject](grading-and-results.md#per-subject-breakdown) on the result page, so the numbers always agree with it.

---

## Guest attempts join the account

On an exam open to anyone, visitors can take the exam without an account. If that visitor then **signs in on your site in the same browser** (a new member signs in after registering), the attempts they made as a guest in that browser within the last day become their account's:

- the attempts and their results appear in **My Attempts** and on **My progress by subject**;
- a certificate earned as a guest moves with its attempt and appears in **My Certificates**.

This lets you offer a free trial exam: a visitor takes it as a guest, then joins your site and keeps the result.

The rules:

- Only attempts made **in that browser** are joined. They are found by the guest key the browser keeps for each exam, never by name or email address, so nobody can claim another person's attempt by registering with their email.
- An attempt that already belongs to an account is never moved.
- Attempts started from an LMS (LTI) stay with the LMS learner.
- The attempts count toward the exam's attempt limit for that account from then on. An account that had already used its attempts may end up above the limit; it cannot start a new attempt until the limit allows it.
- After the join, the browser forgets its guest keys, so a different person using the same browser later starts afresh.

The browser keeps its guest key for about a day. If the visitor signs in later than that, uses another browser or device, or clears their cookies first, the guest attempt cannot be matched and stays a guest attempt. Its result is still reachable from the link the visitor was given.

---

## See also

- [Grading and results](grading-and-results.md)
- [Site menu items and modules](../configuration/site-modules.md)
- [Access gates](../configuration/access-gates.md)
- [Certificates](certificates.md)
