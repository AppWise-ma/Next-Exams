---
name: nextexams-troubleshooting
description: Find out why something does not work in Next Exams (Joomla exam builder) - a learner cannot start an exam, answers do not save, a result or score does not show, no certificate or e-mail, an attempt stuck in progress, a missing menu item or 403, webhooks, REST API, LTI, the MCP server or an import failing. Use when someone reports a Next Exams problem, with or without a Next Exams MCP connection.
---

# Next Exams troubleshooting

Find the cause before changing anything, tell the person what you found, then propose the fix. The product's troubleshooting pages are in [references/docs/](references/docs/): start with [troubleshooting.md](references/docs/troubleshooting.md) and the [FAQ](references/docs/faq.md).

With a Next Exams MCP connection, read-only tools are enough to diagnose: a key with **Exams** and **Attempts and grading** at Read. Call `whoami` first: every date the tools show is in **the user's** time zone, which may not be the learner's.

## Triage

| Symptom | First checks | Page |
|---|---|---|
| A learner cannot start an exam | Published? Window (`open_from`, `open_until`)? `access_type` and the learner's place in it? Attempts used (`max_attempts`, `attempt_list` for the learner)? | [access gates](references/docs/configuration/access-gates.md), [troubleshooting](references/docs/troubleshooting.md) |
| The exam page says not authorised, or is empty | Menu item and access level; the exam's access type; a cached page | [troubleshooting](references/docs/troubleshooting.md), [SEF URLs](references/docs/configuration/sef-urls.md) |
| Answers do not save | Session expired, a firewall blocking the autosave request, the attempt closed or paused | [exam runner](references/docs/features/exam-runner.md), [troubleshooting](references/docs/troubleshooting.md) |
| No result, or "pending" | `attempt_get` status: `submitted` = answers wait for a grader (`grading_queue`). Then the exam's `result_release` | [grading and results](references/docs/features/grading-and-results.md) |
| No pass / fail, or no correct answers on the result | `show_pass_fail` and `show_answers` are off: a setting, not a fault | [grading and results](references/docs/features/grading-and-results.md) |
| No certificate | Certificates app on? A certificate template on the exam? Did the attempt pass? Results released? `certificate_list` for the learner | [certificates](references/docs/features/certificates.md) |
| No e-mail | Notifications app on, the template exists and is on, Joomla's mail settings, results released (result e-mails wait for release) | [notifications](references/docs/configuration/notifications.md) |
| Attempt stuck "in progress" | The exam's auto-close rules (deadline, idle, window); scheduled tasks running | [scheduled tasks](references/docs/configuration/scheduled-tasks.md), [live monitoring](references/docs/features/live-monitoring.md) |
| A menu item is missing, or a 403 | The app is off in App Manager, or the user's Next Exams role lacks the permission | [App Manager](references/docs/configuration/app-manager.md), [roles](references/docs/configuration/roles-and-permissions.md) |
| An import skipped questions | The preview's warnings; run the `nextexams-question-import` validator on the file | [import and export](references/docs/features/import-export.md) |
| MCP: "Missing MCP key", "Invalid or expired MCP key", 404, "HTTPS is required" | Key sent as `Authorization: Bearer nxm_...`; key revoked, expired or switched off; MCP Server app off; site not on HTTPS | [MCP server](references/docs/configuration/mcp-server.md) |
| REST API refused | Token scope, the token owner's role, the `Authorization` header stripped by the server (use `X-NextExams-Token`) | [REST API](references/docs/rest-api/getting-started.md) |
| Webhooks pending or failing | The endpoint's answer, a private address refused, the scheduled task | [webhooks](references/docs/webhooks/setup.md) |
| LTI launch fails | Platform registration, deployment id, the iframe and cookies | [LTI 1.3](references/docs/integrations/lti.md) |
| Listening audio or speaking | The private storage check, HTTPS for the microphone | [listening audio](references/docs/features/listening-audio.md), [speaking](references/docs/features/speaking-questions.md) |

## Checks through MCP

**Cannot start.** `exam_get`:

1. `published`: an unpublished exam is not shown on the site.
2. `open_from` / `open_until`: shown in the user's zone. A learner elsewhere sees the same moment in their own zone.
3. `access_type`: `open` (anyone, guests too), `guest`, `access_level` (a Joomla viewing level), `code` (an access code), `restricted` (cohorts, groups or users on its list), `pass` (an access pass; a guest must log in). For `restricted`, check the learner's cohorts with `cohort_list`; for `pass`, `pass_grant_list` with the learner's `user_id` (status `active`, start and end).
4. `max_attempts` and `running_attempts`, then `attempt_list` with `exam_id` and the learner's name. An attempt still `in_progress` is resumed, not restarted. A wait between attempts (cooldown) is set in the Exam Studio and not shown by `exam_get`.

**No result.** `attempt_get`: `graded` means marked; `submitted` with answers where `needs_grading` is true means a grader must finish (`grading_queue`). Then `exam_get` `result_release`: `manual` holds results until a person releases them, `scheduled` until `release_at`, `after_close` until `open_until`.

**No certificate.** Certificates are issued when an attempt passes and the exam has a certificate template (set in the Exam Studio; `exam_get` does not show it). Until the result is released the learner cannot see or download it and its e-mail waits. `certificate_list` with the exam or the learner's name: revoked and expired ones are listed as such.

**Stuck attempt.** An attempt left open (tab closed) stays `in_progress` until an auto-close rule hands it in or abandons it: the deadline, the idle time or the exam window. The rules run from Joomla's scheduled tasks and when staff open the attempts list or the Live Monitor. An untimed exam with no idle rule keeps the attempt open: suggest a rule, or ending it from the Live Monitor.

## When to stop

Server errors (a white page, error 500, PHP messages) are not visible to the MCP tools. Ask the person for Joomla's System Information and the server error log. Next Exams writes its own log entries under the category `com_nextexams`; they are kept only after an administrator adds that category in **Global Configuration → Logging**. Then contact NextSoftware ([nextsoftware.dev/contact](https://www.nextsoftware.dev/contact)) with what was found.
