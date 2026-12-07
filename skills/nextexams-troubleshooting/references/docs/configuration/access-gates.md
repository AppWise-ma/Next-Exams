# Access Gates

The access gate decides who may start an exam. It is set per exam in the Exam Studio, on the **Access** panel of **Exam settings**, and enforced on the server every time someone tries to begin — not merely reflected in what the interface offers.

---

## The six access types

| Type | Who may start | Typical use |
|---|---|---|
| Access level | **Logged-in** users whose Joomla view levels include the one you pick. A guest is always asked to log in, even with the Public level | Members-only exams you already segment by view level; Registered for "any logged-in user" |
| Open (anyone) | Anyone. Logged-in users start at once; a guest follows the **Anonymous attempts** setting (by default, straight in) | A public exam or a practice quiz anyone may try |
| Access code | Anyone who supplies the correct code; a guest then follows the **Anonymous attempts** setting | A code read out in a classroom or emailed to a group |
| Guest (name / email) | Anyone who gives a name and email first, whatever the Anonymous attempts setting | Assessment for people you do not want to register |
| Restricted | Only people on an allow-list | Cohort-based enrolment. See [Cohorts and enrollment](../configuration/cohorts-and-enrollment.md) |
| Access pass | Signed-in learners holding an active access pass whose plan lists the exam | Paid or time-limited access. See [Access pass](#access-pass) below |

> **A fully open exam** is the **Open (anyone)** type, with **Configuration → Settings → Anonymous attempts** left at *Allow — identify by browser session* (the default). The **Access level** type always needs a logged-in user: choosing Joomla's Public level there still asks guests to log in.

### Anonymous attempts

This global setting decides what a visitor who is not logged in meets on an **Open (anyone)** or **Access code** exam. It does not change the other types.

| Anonymous attempts | A guest on an Open or Access code exam |
|---|---|
| Allow — identify by browser session (default) | Starts at once; the attempt is tied to their browser session |
| Require login | Is asked to log in |
| Ask for name and email first | Gives a name and email, then starts |

---

## How the gate is evaluated

The gate is a sequence of checks. The **first failing condition is the one reported**, so an examinee sees a single actionable reason rather than a list.

1. Is the exam published?
2. Is now inside the opening window?
3. Does the person satisfy the access type?
4. Have they attempts remaining?
5. Has any cooldown elapsed?

The gate is evaluated on the exam page *and* re-evaluated when the attempt is actually started. Passing the gate does not mint a pass that can be replayed later.

---

## Windows

| Field | Meaning |
|---|---|
| Open from | The exam cannot be started before this time |
| Open until | The exam cannot be started after this time |
| Due at | Used by cohort access rules for per-cohort deadlines |

All are absolute times. Two consequences worth planning for:

- An attempt **in progress** when the closing time passes is not killed mid-question, but a **resume** attempted after the closing time finalises the attempt rather than reopening it.
- Leaving both blank means the exam is available whenever it is published, which is usually what you want for practice material.

---

## Attempt caps and cooldown

| Field | Effect |
|---|---|
| Maximum attempts | How many times one person may sit the exam |
| Cooldown | Minutes that must pass between one attempt ending and the next starting |

Both are checked at start, next to each other, and both are **ignored by practice attempts**. Practising never consumes a real allowance, and never makes someone wait before their real attempt.

---

## Guests

An exam open to guests is sat by someone with no Joomla account. Next Exams still tracks the attempt properly:

- A token identifies the guest's attempt, so they can return to it and later download a certificate they earned.
- The **Guest (name / email)** type collects a name and email so the attempt is attributable, which matters if the result will be used for anything.
- The global **Anonymous attempts** setting decides how a guest on an Open or Access code exam is identified; see [Anonymous attempts](#anonymous-attempts) above.

---

## Access codes

An access code is compared on the server. Codes are exact — leading and trailing whitespace is stripped, but case matters.

> **Warning:** access-code entry is **not rate-limited**. A code is a convenience for a known audience, not a security control, and a short or guessable code is guessable. Treat a code-gated exam as protected against casual access, not against a determined attacker. Where the audience is known in advance, restricted access with a cohort is the stronger choice.

---

## Access pass

The **Access pass** type opens an exam only to signed-in learners who hold an active [access pass](../features/access-passes.md) whose plan lists this exam. It needs the Access Passes app, which is off by default.

- **A guest is asked to sign in.** A pass always belongs to a Joomla account.
- **Without a pass** the learner is told: *This exam needs an access pass, and your account has no active pass for it.*
- **The exam's own rules still apply**: the opening window, the attempt limit and the cooldown are checked for pass holders as for anyone.
- **A pass that ends mid-attempt** lets the learner finish, and resume, the attempt already started; it admits no new one.
- **The exam page and My Exams** show the holder *Access until* their pass's end, in their own timezone.

A plan can also list **cohorts**. While a pass lasts, its holder counts as a member of those cohorts, so **Restricted** exams whose allow-list names them admit the holder too — no need to change their access type.

The gate reads passes whether or not the Access Passes app is on. Switching the app off never opens an **Access pass** exam to people without a pass, and never shuts out someone who holds one.

---

## LTI launches

A launch from an LMS bypasses the normal gate for that exam. The learner arrives already authorised by the platform, and the session is marked as LTI-authorised for that specific exam — scoped to it, not to the site as a whole. No new access type is needed on the exam.

See [LTI 1.3](../integrations/lti.md).

---

## Access control

| Action | Required permission |
|---|---|
| Change an exam's access type | `exams` — **edit** |
| Choose a cohort for restricted access | Also `cohorts` — **view** |
| Sit an exam | None beyond the gate itself |

The gate is enforced in the exam view **and** in the runner. An examinee who reaches a runner URL directly, without passing the gate, is refused there too.

---

## See also

- [Cohorts and enrollment](../configuration/cohorts-and-enrollment.md)
- [Exam Studio](https://www.nextsoftware.dev/documentation/next-exams/features/exam-builder)
- [LTI 1.3](../integrations/lti.md)
- [Exam Runner](../features/exam-runner.md)
