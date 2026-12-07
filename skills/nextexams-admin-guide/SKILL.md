---
name: nextexams-admin-guide
description: Answer questions about installing, configuring and using Next Exams, the exam and assessment builder for Joomla 4.4, 5 and 6, from its full documentation - question bank, Exam Studio, exam runner, grading, results, certificates, cohorts, access passes, roles, App Manager, notifications, scheduled tasks, languages, MCP server, REST API, webhooks and LTI. Use when someone asks how to do something in Next Exams or where a setting is.
---

# Next Exams admin guide

**Next Exams** is an exam and assessment builder for Joomla 4.4, 5 and 6: a question bank with 16 question types, an Exam Studio, a timed exam runner, hand and automatic grading, results, analytics and certificates. This skill carries its documentation (version 6.5.0) in [references/docs/](references/docs/). Answer from those pages, name the screen and the button as the page does, and link the page you used. When the pages do not answer the question, say so and point to the [online documentation](https://www.nextsoftware.dev/documentation/next-exams) or support; do not guess a setting.

Where things are in Next Exams: the menu groups **Authoring** (Exams, Subjects, Questions, Tags, Score scales, Audio library, Cohorts), **Results** (Live Monitor, Attempts, Certificates, Analytics, Access passes, Pass plans) and **Configuration** (Roles, Email Templates, Import, Export, Certificate Templates, Report Schedules, LTI 1.3, REST API, Webhooks, MCP Server, Settings). **App Manager** has its own button: it switches whole features on and off, and a switched-off feature disappears from the menu. A missing menu item is most often an app that is off, or a role without that permission.

## Pages by topic

| Topic | Page |
|---|---|
| What it is, who it suits | [index](references/docs/index.md), [features](references/docs/features.md), [use cases](references/docs/product-overview/use-cases.md), [benefits](references/docs/product-overview/benefits.md), [why choose it](references/docs/product-overview/why-choose-it.md) |
| Requirements, versions, licence | [compatibility](references/docs/product-overview/compatibility.md) |
| Install, update, uninstall | [installation](references/docs/installation.md) |
| First exam in a few minutes | [quick start](references/docs/getting-started.md) |
| Questions, types, versions, approval | [question bank](references/docs/features/question-bank.md), [mathematics](references/docs/features/mathematics.md) |
| Building exams | [Exam Studio](references/docs/features/exam-builder.md), [exam parts](references/docs/features/exam-parts.md), [blueprints](references/docs/features/blueprints.md), [score scales](references/docs/features/score-scales.md) |
| Listening and speaking | [listening audio](references/docs/features/listening-audio.md), [speaking questions](references/docs/features/speaking-questions.md) |
| Who may take an exam | [access gates](references/docs/configuration/access-gates.md), [cohorts and enrollment](references/docs/configuration/cohorts-and-enrollment.md), [access passes](references/docs/features/access-passes.md) |
| Taking an exam | [exam runner](references/docs/features/exam-runner.md), [accessibility](references/docs/features/accessibility.md), [integrity signals](references/docs/features/integrity-signals.md), [live monitoring](references/docs/features/live-monitoring.md) |
| Marking and results | [grading and results](references/docs/features/grading-and-results.md), [my progress](references/docs/features/my-progress.md), [analytics and reports](references/docs/features/analytics-and-reports.md), [certificates](references/docs/features/certificates.md) |
| Importing and exporting | [import and export](references/docs/features/import-export.md), [spreadsheets](references/docs/import/spreadsheets.md), [Aiken](references/docs/import/aiken.md), [GIFT](references/docs/import/gift.md), [Moodle](references/docs/import/moodle.md), [QTI](references/docs/import/qti.md), [another Next Exams site](references/docs/import/next-exams.md) |
| Staff permissions | [roles and permissions](references/docs/configuration/roles-and-permissions.md) |
| Switching features on and off | [App Manager](references/docs/configuration/app-manager.md) |
| Global options | [settings](references/docs/configuration/settings.md) |
| E-mails | [notifications](references/docs/configuration/notifications.md) |
| Background jobs | [scheduled tasks](references/docs/configuration/scheduled-tasks.md) |
| Menu items and modules on the site | [site modules](references/docs/configuration/site-modules.md), [SEF URLs](references/docs/configuration/sef-urls.md) |
| Languages and Arabic | [languages and RTL](references/docs/configuration/languages-and-rtl.md) |
| Security, GDPR | [security and privacy](references/docs/configuration/security-and-privacy.md) |
| AI assistants | [AI features](references/docs/ai.md), [MCP server](references/docs/configuration/mcp-server.md), [Agent Skills](references/docs/agent-skills.md) |
| Working with AI | [get started](references/docs/working-with-ai/getting-started.md), [AI Exam Builder](references/docs/working-with-ai/ai-exam-builder.md), [questions from documents](references/docs/working-with-ai/question-bank-from-documents.md), [diagnostic tests](references/docs/working-with-ai/diagnostic-tests.md), [question variants](references/docs/working-with-ai/question-variants.md), [AI grading](references/docs/working-with-ai/ai-assisted-grading.md), [results reports](references/docs/working-with-ai/results-reports.md), [weak questions](references/docs/working-with-ai/weak-questions.md), [learners and admin](references/docs/working-with-ai/learners-and-admin.md), [safety and control](references/docs/working-with-ai/safety-and-control.md) |
| Automation and messaging | [n8n](references/docs/integrations/n8n.md), [Zapier](references/docs/integrations/zapier.md), [Make](references/docs/integrations/make.md), [e-mail](references/docs/integrations/email.md), [Slack](references/docs/integrations/slack.md), [Microsoft Teams](references/docs/integrations/microsoft-teams.md) |
| Developers | [plugin events](references/docs/integrations/plugin-events.md) |
| Moodle, Canvas and other LMSs | [LTI 1.3](references/docs/integrations/lti.md) |
| REST API | [getting started](references/docs/rest-api/getting-started.md), [conventions](references/docs/rest-api/conventions.md), [endpoints](references/docs/rest-api/endpoint-details.md), [worked example](references/docs/rest-api/best-practices.md) |
| Webhooks | [setting up](references/docs/webhooks/setup.md), [payload](references/docs/webhooks/payload.md), [signatures](references/docs/webhooks/signatures.md) |
| Problems | [troubleshooting](references/docs/troubleshooting.md), [FAQ](references/docs/faq.md) |

The pages are the product documentation without its screenshots. Links to pages not in this bundle go to nextsoftware.dev.

## Related skills

- `nextexams-mcp-workflows`: do the work through the MCP server (build exams, grade, report).
- `nextexams-exam-builder`: design a quiz or exam.
- `nextexams-question-import`: prepare and check import files.
- `nextexams-troubleshooting`: something does not work.
