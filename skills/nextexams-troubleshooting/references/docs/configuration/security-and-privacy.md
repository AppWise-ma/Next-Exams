# Security and Privacy

Assessment data is sensitive. A Next Exams installation holds answer keys, individual results, invigilator notes, and often the names and email addresses of people who are not registered users of the site. This page collects the controls that protect them.

---

## GDPR export and erasure

Next Exams integrates with Joomla's own privacy component. A subject-access request handled through **Users → Privacy** includes the person's Next Exams data, and an erasure request removes or pseudonymises it:

| Data | Export | Erasure |
|---|---|---|
| Attempts and responses | Included | Kept, with any guest name and email cleared, so statistics stay intact |
| Certificates | Included | Pseudonymised: the recipient becomes *Removed* |
| Highlights and private notes | Included | **Deleted** |
| Speaking recordings | Listed: when, which question, how long | **Deleted**, files and all. The marks given stay |
| Access passes | Included, with their plans | **Deleted** |
| Leaderboard opt-in | — | Deleted |

Notes and recordings are deleted rather than pseudonymised because they *are* the person — their own words and their voice — and nothing aggregate is built on them.

**This integration is never switched off.** It belongs to the Joomla Ecosystem app alongside the article macro and Smart Search adapter, but unlike those two it ignores the app switch entirely.

The reasoning is that GDPR export and erasure are a legal obligation rather than a feature. If the privacy plugin could be disabled, Joomla's privacy component would return a **silently incomplete** export — which is worse than no export at all, because the operator would believe they had complied.

For the same reason the Smart Search adapter stops indexing when the app is off but never purges the existing index. An App Manager toggle must not be destructive.

---

## Personal data in the component

| Where | What it holds |
|---|---|
| Attempts and responses | What each person answered and scored |
| Cohort rosters | Names and email addresses, including of people with no account |
| Certificates | Recipient names, exam titles, issue dates |
| Monitor log | Which invigilator acted on which attempt |
| Integrity signals | Behavioural counters per attempt |
| Highlights and private notes | What an examinee marked and wrote while reading a part. **Never shown to staff** — see [Exam parts](https://www.nextsoftware.dev/documentation/next-exams/features/exam-parts#highlights-and-private-notes) |
| Speaking recordings | The examinee's recorded voice, in the private folder below |
| Access passes | Who holds which plan, from when to when, and the shop's order reference |

Rosters deserve particular care because they can contain data about people who have never used your site. Viewing one requires the cohorts view permission.

The public certificate verification page is designed around this: it is keyed by a **random token rather than the sequential certificate number**, precisely so nobody can walk the number series and harvest recipient names and exam titles. It is also served with no-store and marked as not to be indexed.

---

## Endpoint gating

Two properties are worth stating explicitly if you are assessing the component.

**Reads are gated as strictly as writes.** Listing questions exposes answer keys; listing cohorts exposes invitee emails; listing roles exposes the permission matrix. All require their view permission.

**Permission declaration is structural, not remembered.** Every controller must declare the feature and action it requires, and that check runs before the generic list, read, save, delete and publish operations. A controller that omits the declaration fails to load rather than defaulting to open. The pattern is deliberate: a rule the structure enforces beats a rule every new controller's author has to recall.

The same reasoning governs the public endpoints. Where an action targets a specific object — an invigilator acting on one attempt — the exam that authorises the action is **re-read from the attempt** rather than taken from the request, so a credential scoped to one exam cannot be used against another.

---

## Anonymous endpoints

Some endpoints must be reachable without a Joomla login, because the people using them are guests: the exam runner, certificate download, certificate verification, LTI launches and the monitoring board.

Each authorises itself rather than relying on a session, and each is deliberately narrow:

| Endpoint | Credential |
|---|---|
| Runner | Ownership of the attempt, by user or guest token |
| Certificate download | Administrator permission, ownership, or the attempt's guest token |
| Certificate verification | None — public by design, and shows no PDF |
| Listening audio | A signed, expiring token for one attempt and part, re-checked against the attempt and the part's rules on every request |
| Speaking recording upload | Ownership of the attempt, re-read with the question and its part on every piece |
| LTI | The platform's signed launch token |
| Monitor | A monitoring role permission, or a redeemed grant scoped to one exam |

---

## Invigilator grants

Grants are covered fully under [Live monitoring](../features/live-monitoring.md); two properties belong here as well.

**A grant is always scoped to one exam.** There is no all-exams grant, because an unscoped link would expose every examinee in the system to whoever received the link.

**A grant can never end an exam.** Force-submit and pause are structurally excluded from what any grant can carry, so a leaked link cannot end anybody's attempt. Nor can it get there another way: a grant's request to take time *away* is refused (6.1.0 — before that, a negative extension could move a deadline into the past), and the room-wide **Give everyone more time** needs a Joomla account, never a grant.

PINs are rate-limited per IP address, five attempts before a lockout, because six digits is only a million possibilities. Note that **access codes on exams are not rate-limited** — an access code is a convenience for a known audience, not a security control.

---

## Outbound request protection

Webhooks refuse to send to loopback, private, reserved or link-local addresses, checked at send time as well as save time, and do not follow redirects. This prevents the site being used to reach services on your internal network. There is an opt-in for genuine on-premises receivers. See [Webhooks](../webhooks/setup.md).

---

## Uploads

The media library accepts raster images only — PNG, JPEG, GIF and WebP. **SVG is excluded deliberately**, because an SVG can carry script. Every upload is validated by extension and by inspecting the actual image data, so a script renamed with an image extension is rejected. Uploads go to a single curated folder with a directory-listing guard.

There is no file-type custom field, so custom fields cannot be used as an upload route.

Listening audio (MP3 and M4A) and speaking recordings are checked the same way, by their contents: a file must begin the way real audio does, and a script hidden behind an audio signature is refused.

---

## Private storage

Two kinds of file must never be downloadable by whoever learns their address: [listening audio](../features/listening-audio.md), which is an exam paper, and [speaking recordings](../features/speaking-questions.md), which are a person's voice. Both live under one private folder:

```text
images/com_nextexams/private/audio/
images/com_nextexams/private/recordings/
```

- Files are stored under **random names** and are never linked to.
- They are served only through Next Exams, which checks the request every time: a recording to the learner sitting that part while its rules allow, a speaking take only to someone allowed to grade.
- Responses are marked not to be stored or indexed.
- Before every write, Next Exams puts an `.htaccess` (Apache), a `web.config` (IIS) and an empty `index.html` into the folder and its subfolders, and rewrites them if they were removed or changed.

**nginx ignores those files.** On nginx, add the `location` rule given under [Hosting requirements](../features/listening-audio.md#hosting-requirements). The App Manager checks over HTTP that the folder is refused, and warns on the Listening Audio and Speaking cards when it is not.

Back up this folder with the rest of the site; it is not in the database.

---

## Logging

Operational failures — a webhook that would not send, a certificate that would not render — are written to the **`com_nextexams`** log category.

Nothing is written until you enable it, in **System → Global Configuration → Logging**. This follows Joomla's own convention for categories like `deprecated` and `databasequery`, and is deliberate: registering an always-on log file would write to disk on every installation for a background failure most sites never hit.

Next Exams specifically avoids Joomla's `jerror` category, because entries in that category are enqueued as **user-visible messages**. A failed webhook or a certificate render error would otherwise print internal English text onto whatever page an examinee happened to be looking at.

---

## Page caching

Joomla's **System - Page Cache** plugin stores a whole page for one guest and replays it to the next. Exam pages are personal even for a guest — someone sitting an exam by access code, invitation or LMS launch is a guest — so Next Exams tells the plugin never to store or replay any of its own site pages. The rest of your site is cached as before, and there is nothing to configure.

> **Note:** versions before 6.2.0 did not do this. On those versions, with System - Page Cache switched on, a guest could be shown another guest's exam or result page. Update, or add `option=com_nextexams` and your exam menu paths to the plugin's exclusions.

A reverse proxy or CDN in front of the site is outside Joomla's control: configure it not to cache Next Exams URLs for visitors.

---

## Transport

Use HTTPS. Examinee answers, access codes, API bearer tokens and LTI launch tokens all transit on every request, and none of them are safe in plain text.

---

## Access control

| Action | Required permission |
|---|---|
| Handle a privacy request | Joomla's own privacy permissions |
| View cohort rosters | `cohorts` — **view** |
| Enable the log category | Joomla Global Configuration |

---

## See also

- [Roles and permissions](../configuration/roles-and-permissions.md)
- [App Manager](../configuration/app-manager.md)
- [Webhooks](../webhooks/setup.md)
- [Cohorts and enrollment](../configuration/cohorts-and-enrollment.md)
