# Benefits

These are the benefits we see in Next Exams' design. What you gain depends on how you assess people, so treat this list as a starting point: adapt the software to your needs and you may find benefits of your own.

## For authors and teachers

- **Reusable questions**
  - Questions live in a [bank](../features/question-bank.md), independently of exams
  - Rewording a question updates it everywhere, except in attempts already under way. Changing the answers of an answered question saves a new version for the exams you choose
- **Less marking**
  - Fourteen of the fifteen question types [grade themselves](../features/grading-and-results.md#automatic-grading)
  - Essays queue for a human marker
- **Evidence about your questions:** [item analysis](../features/analytics-and-reports.md#item-analysis) shows difficulty and discrimination
- **Existing work carries over:** [import](../features/import-export.md) from CSV, Aiken, GIFT, Moodle XML or QTI 2.1

## For examinees

- **Answers are kept:** the runner autosaves, so someone who closes the browser can return and continue, until the time limit, closing time or inactivity period is reached
- **A paper that doesn't shift:** the question set is frozen at start, so editing the exam never changes a running attempt
- **No half-marked papers:** review stays locked until every essay is marked
- **Clear next steps:** [per-subject breakdowns](../features/grading-and-results.md#per-subject-breakdown) name the areas to revise
- **An accessible exam flow:** remediated to [WCAG 2.1 AA](../features/accessibility.md), based on our own testing
- **Works with scripting off:** the runner still submits without JavaScript

## For invigilators

- **See who needs help first:** the [live board](../features/live-monitoring.md) puts whoever needs a human at the top
- **Act quickly:** one-click help for a person, or for a whole room with a Joomla account that has the permission
- **No Joomla account needed:** invites work by link, PIN or QR code, always scoped to a single exam, with fewer actions than a Joomla account
- **A record of what happened:** every action is written to an audit log

## For administrators and developers

- **Assessment stays on your site:** questions, results and personal data stay in your own Joomla installation
- **Enable only what you use:** the [App Manager](../configuration/app-manager.md) switches twenty-one optional capabilities off without deleting data
- **Trusted scoring:** the clock, question set and score live on the server, so a tampered browser changes nothing
- **Privacy tools:** [GDPR export and erasure](../configuration/security-and-privacy.md#gdpr-export-and-erasure) through Joomla's privacy component
- **Open to integration:** [LTI 1.3](../integrations/lti.md), signed [webhooks](../webhooks/setup.md) and a [REST API](../rest-api/getting-started.md)
- **Open licence:** GNU General Public License v2 or later
