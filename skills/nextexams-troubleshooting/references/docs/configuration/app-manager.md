# App Manager

Next Exams is a large suite, and most sites do not need all of it. The **App Manager** (at the bottom of the Next Exams sidebar) turns whole capabilities on and off from one card grid, so an installation that only runs quizzes is not cluttered with LTI platforms, webhook endpoints and certificate designers.

---

## What an app is

An app is one capability. There are **thirty-three**, in five categories, and twenty-seven of them can be switched off.

| Category | Apps |
|---|---|
| Core | Subjects · Question Bank · Exams · Attempts & Grading · Roles & Permissions · Settings |
| Learner experience | Certificates · Live Monitoring · Practice Mode · Site Modules |
| Authoring | Tags · Custom Fields · Media Library · Math Rendering · Advanced Question Types · Visual Question Types · Exam Parts · Score Scales · Speaking · Listening Audio · Exam Blueprints · Versioning & Approval · Import / Export |
| Insight | Analytics & Reports · Integrity Signals |
| Integrations | Notifications & Email · Cohorts & Enrollment · Webhooks · LTI 1.3 · API Tokens · MCP Server · Joomla Ecosystem · Access Passes |

The six **core** apps cannot be switched off. They have no toggle and no underlying setting, so a core app cannot be disabled even by a hand-crafted request. Everything the component fundamentally is — subjects, questions, exams, attempts, roles and settings — stays.

Of the other twenty-seven, all are **on by default except Access Passes and MCP Server**. Switch on Access Passes when you want to sell or hand out timed access, and MCP Server when you want AI assistants to work with Next Exams.

### New in 6.5.0

| App | What it adds | Guide |
|---|---|---|
| MCP Server | Lets AI assistants such as Claude work with your exams, questions, grading and results, with keys you control. **Off by default** | [MCP Server](mcp-server.md) |

### New in 6.3.0

| App | What it adds | Guide |
|---|---|---|
| Exam Parts | Parts with passages, a split screen, their own timer and reading time, and an exit rule; highlights and private notes | [Exam parts](https://www.nextsoftware.dev/documentation/next-exams/features/exam-parts) |
| Score Scales | Scaled scores and grades, with the grade deciding pass | [Score scales](https://www.nextsoftware.dev/documentation/next-exams/features/score-scales) |
| Speaking | The recorded speaking question type | [Speaking questions](../features/speaking-questions.md) |
| Listening Audio | A recording played in a part, under exam conditions or with a simple player | [Listening audio](../features/listening-audio.md) |
| Exam Blueprints | **New from blueprint**: OET-style and IELTS-style paper structures. **Needs Exam Parts** | [Blueprints](https://www.nextsoftware.dev/documentation/next-exams/features/blueprints) |
| Access Passes | Timed access to exams and cohorts, granted by hand, by CSV or through the REST API. **Off by default** | [Access passes](../features/access-passes.md) |

### Coming soon

Some cards announce an app that is not released yet, marked **Coming soon**. Today that is **Next Shop**, our upcoming shopping cart, for selling exams and access passes. A coming-soon card has no switch and cannot be turned on, and it is not counted in the number of apps. When it is released it will appear here, ready to switch on.

### The detail panel

Selecting a card opens its details: **Where it appears**, **While it is off**, what it **Needs** and which apps it is **Used by**, and whether it is **In use**. Search and the category list narrow the grid. Turning on an app that needs another one that is off offers to turn both on; turning off an app others depend on names the apps that will stop too.

---

## What disabling does

Disabling is hide **and** hard-block, at four separate layers:

| Layer | Effect |
|---|---|
| Navigation | The nav item, its route and any dashboard widget disappear |
| Administrator endpoints | Requests to that app's tasks are refused |
| Site endpoints | Site views return 404; public JSON tasks refuse with an `APP_DISABLED` code |
| Plugins and tasks | Event listeners no-op and scheduled routines skip |

The site-side gate runs **before** the guest and management checks, because the switchable public endpoints — LTI launches, the monitoring board, certificate downloads — are exactly the ones an anonymous visitor can reach without passing those checks.

---

## What disabling never does

**Data is never touched.** Turning an app off deletes nothing, and turning it back on restores the capability exactly as it was, with all its records intact. That is why the confirmation dialog warns you about what will stop *working* rather than what will be *deleted* — and why it shows you the usage counts, so you know what you are switching off.

Three behaviours are deliberately exempt, and should not be "fixed":

1. **Disabling never widens access.** With Cohorts off, existing restricted-access rules keep being enforced; only the authoring interface goes. Silently opening a restricted exam because an app was switched off would be a security regression.
2. **Grading and in-flight attempts are never gated.** An attempt already running is undisturbed. Practice mode is applied where the paper is frozen, so a running practice attempt stays a practice attempt.
3. **Existing advanced, visual and speaking questions keep working.** Turning off Advanced Question Types stops authors creating *new* ordering, matching, EMQ and cloze questions; turning off Visual Question Types does the same for image choice, range, hotspot, image marking, graph and puzzle, and Speaking for speaking questions. Existing ones keep rendering, recording and grading.

The 6.3.0 apps follow the same rule. With Exam Parts, Score Scales or Listening Audio off, exams that already use parts, a scale or a recording keep running, grading and playing exactly as before; only the authoring controls go. With Access Passes off, passes already granted keep admitting their holders, exams set to **Access pass** stay closed to everyone else, and passes still expire.

One more exemption is a legal rather than a design decision: **GDPR export and erasure are never switched off**, even when the Joomla Ecosystem app is disabled. That app controls the article macro and Smart Search indexing. Privacy obligations are not a feature to be toggled, and a disabled privacy integration would make Joomla's own privacy component return a silently incomplete export.

Relatedly, the Smart Search adapter stops *indexing* when the app is off but never purges the existing index — an App Manager toggle must not be destructive.

---

## Status

Each card shows one of three states:

| State | Meaning |
|---|---|
| Active | Running normally |
| Inactive | You switched it off |
| Paused | Something it depends on is off — for example Exam Blueprints while Exam Parts is off |

### The private storage warning

While **Listening Audio** or **Speaking** is on, the App Manager checks that the private folder holding recordings cannot be reached from the web. If it can — typically on nginx, which ignores the protection files Next Exams writes — the card says so. See [Hosting requirements](../features/listening-audio.md#hosting-requirements) for the rule to add.

---

## Failing open

Every resolution path fails **open**, on purpose:

- A missing settings row falls back to the app's built-in default.
- An unrecognised app key is treated as enabled.
- A settings table that cannot be read does not disable the product.

The reasoning is that a half-applied migration or a database hiccup should never black out a working assessment system. The failure mode of this feature is "too much is available", not "nothing works".

---

## The page that switches things back on

The App Manager itself has **no app gate**. Switching every app off must never hide the page that switches them back on, so it is reachable whatever else is disabled. It sits outside the Configuration group in the navigation for the same reason.

---

## Saving

Saving reloads the page. The enabled map is read once when the application boots, and the application navigates by URL fragment without re-fetching the page, so a reload is the only reliable way to apply the change everywhere at once.

---

## Access control

| Action | Required permission |
|---|---|
| View app status | `configuration` — **manage_settings** |
| Enable or disable an app | `configuration` — **manage_settings** |

Core apps cannot be toggled, whatever the permission.

---

## See also

- [Settings](../configuration/settings.md)
- [Roles and permissions](../configuration/roles-and-permissions.md)
- [Security and privacy](../configuration/security-and-privacy.md)
- [Features](https://www.nextsoftware.dev/documentation/next-exams/features)
