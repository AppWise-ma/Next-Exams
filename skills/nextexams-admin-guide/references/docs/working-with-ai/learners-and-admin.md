# Learners and admin

Let an AI assistant such as Claude handle the day-to-day admin of Next Exams for you: make a cohort from a pasted class list, give, extend or revoke access passes, look up or revoke certificates, see what is waiting for you, and publish or unpublish exams. Each change is shown first and can be undone.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key that opens the toolsets you need at **Read & write**: **Cohorts**, **Access passes**, **Certificates**, **Exams**.
> - The apps those toolsets belong to switched on: **Cohorts**, **Access passes**, **Certificates**.
> - A Next Exams role that may do the same in the admin.

## What you can ask

```text
Make a cohort "Year 10 Biology 2027" from this list of e-mail addresses.
Add these six learners to the Night class cohort.
Give Dana Kovacs a 30-day pass of the Exam prep plan.
Extend every pass of the Summer course that ends this week by 7 days.
Revoke certificate 2026/0042: it was issued by mistake.
What needs my attention today?
Which exams close in the next seven days?
Unpublish the old Safety induction exam.
```

## Cohorts from a list

A **cohort** is a named group of learners. A restricted exam can admit a cohort, and a pass can include one.

1. Paste the list: e-mail addresses, or names with e-mail addresses, from a spreadsheet or an e-mail.
2. The assistant makes the cohort and adds the learners, up to 500 at a time. An e-mail with no account yet is kept, and matches when that person registers with it.
3. Adding members never removes anyone already in the cohort.

Which exams a cohort may take is set in the Exam Studio, not by the assistant. See [Cohorts and enrollment](../configuration/cohorts-and-enrollment.md).

## Access passes

An **access pass** gives a learner timed access to a set of exams or cohorts. See [Access passes](../features/access-passes.md).

- **Give a pass**: by the learner's user id or the e-mail of their account. Giving a pass again with the same reference (for example an order number) returns the same pass instead of a second one.
- **Extend a pass**: by a number of days, or by the plan's own length, counted from the later of today and the pass's current end.
- **Revoke a pass**: it ends now. An attempt the learner already started can still be finished.

The learner gets the same e-mails, and webhooks are sent, as when you do it in the admin.

## Certificates

The assistant can list issued certificates (by exam, by number or recipient name, or by status: valid, revoked, expired) and revoke one, with a reason. A revoked certificate shows as revoked on its public verify page, and its owner can no longer download it. It is not deleted. See [Certificates](../features/certificates.md).

The assistant cannot issue a certificate by hand. A certificate is issued when an attempt passes.

## What is waiting for you

The assistant can put together a short overview from what it can read:

- attempts waiting to be graded, per exam;
- exams that open or close soon (it reads each exam's open and close dates);
- passes that end soon;
- certificates that expire soon.

## Publish and unpublish exams

Ask it to publish or unpublish an exam by name. Before publishing, it reads the exam and tells you if something looks unfinished, for example a section with no questions. Learners who are in the middle of an attempt can finish it when an exam is unpublished.

## Undo and dry run

Every change is on the **Changes** tab of **Configuration → MCP Server** for 30 days, with **Undo**:

- undoing a new cohort unpublishes it;
- undoing added members puts the old member list back;
- undoing a pass you gave revokes it; undoing an extension or a revoke puts the pass back as it was;
- undoing a certificate revoke makes it valid again.

Undoing a pass or certificate change sends no webhook, so another system that heard about the first change is not told. Ask for a "dry run first" to see what a change would do without saving it.

## Personal data

Learners' names and e-mail addresses go to the AI service you use when the assistant reads them. Next Exams marks these fields as personal data for AI tools that handle it with more care. Only ask for what you need.

## What it cannot do

- Delete anything: learners, cohorts, passes, certificates or exams.
- Create Joomla user accounts or change Joomla user groups.
- Make or change pass plans; that is done on the **Access passes** page.
- Set an exam's access rules, access codes or dates for a cohort; those are set in the Exam Studio.

## Related pages

- [Cohorts and enrollment](../configuration/cohorts-and-enrollment.md)
- [Access passes](../features/access-passes.md)
- [Certificates](../features/certificates.md)
- [Safety and control](safety-and-control.md)
