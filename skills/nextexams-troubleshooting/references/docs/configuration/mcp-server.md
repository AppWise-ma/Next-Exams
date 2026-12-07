# MCP Server

The MCP Server app lets an AI assistant such as Claude work in Next Exams on your Joomla site. MCP (Model Context Protocol) is a standard way for AI assistants to use other software. Claude, Cursor, VS Code and other tools that speak MCP connect to your site with an **MCP key**. You can then ask "build a 20-question quiz on fractions from these notes", "what is waiting to be graded?" or "which questions in the Biology final are too hard?", and the assistant reads and changes Next Exams for you.

MCP Server is an app of its own: switch it on in **App Manager** (it is off on a new site). It works without the other apps. Its tools for results, cohorts, certificates and access passes show only while the Analytics, Cohorts, Certificates and Access passes apps are on.

MCP keys work only on the MCP server. The REST API has its own keys (**API Tokens**), and a key of one kind is refused by the other.

---

## The assistant acts as you

Each MCP key belongs to one person, and the assistant acts as that person:

- It can do only what that person's Next Exams role allows, and only with the tools the key opens. A Viewer's assistant cannot change a question, and no key can go beyond its owner's role. If the owner's role loses a permission later, the key loses the tools that need it.
- Emails, webhooks, certificates and LMS grade passback run exactly as if the person had made the change in Next Exams.
- Answer keys stay out of what a learner sees. The assistant reads them only through the question tools, which need the question bank permission.

Nothing is deleted through the assistant. A question that is in use is retired, not deleted, and a certificate is revoked, not removed. Every change it makes can also be undone on the **Changes** tab.

## The MCP Server page

Open **Configuration → MCP Server**. You see it while the app is on and your role may view **API tokens**. The page has these tabs:

- **Keys**: your MCP keys. You can change and revoke your own. A Super User can switch to **Show everyone's** and change or revoke any key. A revoked key stays in the list, marked revoked, and never works again.
- **Connect**: the server address and the set-up for each AI tool.
- **Tools**: every tool the server offers, with its toolset, its kind and the permission it needs.
- **Settings**: the limits of the MCP server. Super Users only.
- **Health**: checks of the set-up. Super Users only.
- **Changes**: what assistants changed with your keys, with **Undo**.

## Make an MCP key

1. On the **Keys** tab, click **New key**.
2. Under **Name**, say which assistant uses it, for example "Claude on my laptop".
3. Under **What the assistant may use**, set each toolset to **Off**, **Read** or **Read & write**. **Read** opens the toolset's read tools; **Read & write** opens all of them. A level your role does not allow is greyed out. **Quick choice** sets them all at once: **Read only**, **Build exams** (Exams and Question bank at Read & write, the rest at Read) or **Everything I may**.
4. Under **Expires**, choose in 30 days, in 90 days (the default), in a year, or never.
5. Click **Make key**.

The key is shown **once**, with the set-up for each AI tool filled in with it. Copy what you need, then click **I have copied it**. Anyone who has the key can act as you within its toolsets, so keep it as safe as a password.

An MCP key starts with `nxm_`. Every key also opens the **Account and history** tools (who the key acts as, today's date, recent changes); undo comes with a key that may write.

### Change, switch off or revoke a key

- Click **Edit** to rename a key or change its toolsets. The key itself stays the same, so the assistant keeps working with the new choice.
- To turn a key off for a while, click **Edit** and clear **Switched on**. Set it again to turn the key back on.
- Click **Revoke** to stop it for good. Every assistant that uses it loses access at once. The key stays in the list, marked revoked, and cannot be switched back on: make a new one.

A key also stops working when it expires, when its owner's Joomla account is blocked, and while the MCP Server app is switched off.

## Connect your AI tool

The **Connect** tab shows your site's **server address**:

```
https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json
```

Your AI tool sends the key with every request in the `Authorization: Bearer nxm_…` header. Paste your key into the field on the **Connect** tab: the set-up for Claude Code, Claude Desktop, Cursor, VS Code and Windsurf is then filled in for you. The key stays in your browser; it is not sent anywhere.

For example, in Claude Code:

```
claude mcp add --transport http nextexams "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" --header "Authorization: Bearer nxm_YOUR_KEY"
```

The MCP server needs HTTPS. Plain HTTP only works on a local development site (`localhost` or a `.test` address).

Ready-made skills teach an assistant how to work with Next Exams: see [Agent Skills](https://www.nextsoftware.dev/documentation/next-exams/agent-skills). The set-up guides for each AI tool are in the [Next Exams repository on GitHub](https://github.com/AppWise-ma/Next-Exams). For step-by-step tasks (build an exam, grade, report), see [Get started with AI](https://www.nextsoftware.dev/documentation/next-exams/working-with-ai/getting-started).

## What the assistant can do

| Toolset | Read | With Read & write |
| --- | --- | --- |
| Account and history | who the key acts as, your time zone and today's date; the changes made with your keys | undo one of them |
| Exams | list exams, read an exam with its sections and settings | create an exam, change it (title, settings, sections and questions), publish or unpublish it |
| Question bank | list questions, read a question with its answer key; list subjects | create a question, change it, retire it; create a subject |
| Attempts and grading | list attempts, the grading queue, read an attempt with its answers | grade an answer, finish the grading of an attempt |
| Results (Analytics app) | an exam's results overview, item analysis (difficulty and discrimination per question) | |
| Cohorts (Cohorts app) | list cohorts | create a cohort, add members |
| Certificates (Certificates app) | list issued certificates | revoke a certificate |
| Access passes (Access passes app) | pass plans and passes | give, extend and revoke a pass |

A few things to know:

- **Answered questions are protected.** Changing the answers of a question that learners have already answered needs a new version: the assistant names the exams that should use it, and old attempts keep being graded against the old question, as in the Question Bank.
- **Finishing the grading** of an attempt sends the result email, issues a certificate on a pass, fires webhooks and returns the grade to the LMS. The tools mark it as a step that cannot be undone, so a careful assistant asks you first.
- **Every write tool has a dry run.** The assistant can ask "what would this do?" and get the result without saving anything.
- **Two people at once.** A change sent with an out-of-date copy of an exam or question is refused, so an assistant never overwrites someone else's newer change.

The server also offers ready-made prompts that many AI tools show as commands: **Build an exam from notes**, **Work through the grading queue**, **Results report**, **Review weak questions** and **Import questions from text**.

## Undo what an assistant changed

*The Changes tab lists what assistants changed with your keys. Undo puts one change back.*

The **Changes** tab lists what assistants changed with your MCP keys, newest first; a Super User sees everyone's. Click **Undo** to put a change back as it was. Undo is refused when someone has changed the same thing again since, so a later change is never lost. A few changes cannot be undone: finishing the grading of an attempt (the emails and certificates have gone out) and a new version of an answered question.

What undo does and does not do:

- **Undoing a new exam unpublishes it.** The exam stays, unpublished, so nothing that already points to it breaks. Delete it yourself if you do not want it.
- **Undoing a pass extension or a pass revoke** puts the pass back as it was. It sends **no webhook** and fires **no pass event**, so another system that heard about the first change is not told it was undone.
- **Undoing a certificate revoke** makes the certificate valid again. It also sends no webhook.

Changes are kept for 30 days. An assistant can do the same itself: ask it to undo its last change.

## Settings and security

- **Settings** sets the limits of the MCP server (Super Users only):
  - Under **Rate limits per key**: **Requests per minute** (120 by default) and **Changes per minute (write tools)** (30 by default). A key that goes over is refused until the minute is over. 0 = no limit.
  - Under **Wrong keys**: **Wrong keys allowed from one address** (10) and **Within (minutes)** (15). After that many wrong keys from one address within that time, the address is refused for every request, a good key included, until the time is over. It stops anyone guessing keys.
  - **Allowed addresses**: one address or range (CIDR) per line. Empty means any address; others are refused whatever the key.
- **Health** shows whether the app is on, the site is served over HTTPS, and the database supports dry runs.
- Switching the app off in **App Manager** stops every assistant at once: the server address answers "not found". Keys and the change history are kept and work again when the app is switched back on.
- Only a fingerprint (SHA-256) of each key is stored, never the key itself, so a copy of the database does not give anyone access.
- The server refuses requests sent from another website's page (it checks the `Origin` header), requests larger than 1 MB and batches of more than 10 calls.
- If the site also runs Next MCP, our central MCP server for Joomla, the Next Exams tools appear there as well, under Next MCP's own keys and roles.

## Troubleshooting

**The assistant says the key is missing or invalid.** Check that the whole key was copied (it starts with `nxm_` and has 68 characters) and that it is sent in the `Authorization` header. Some hosts remove that header before it reaches Joomla. Then send the key in an `X-NextExams-Token` header instead.

**The key is refused although it is right.** It may be an API token (it starts with `nxk_`) made for the REST API. Make an MCP key on the MCP Server page.

**The server address answers "not found" (404).** The MCP Server app is switched off. Switch it on in **App Manager**.

**"HTTPS is required".** Use your site's `https://` address in the AI tool.

**"This address may not use the MCP server".** A Super User has set **Allowed addresses** in **Settings**, and the computer the assistant runs on is not in the list.

**"Too many requests".** The key went over its rate limit, or the address sent too many wrong keys. Wait the number of seconds the message gives.

**The assistant cannot find a tool.** The key does not open that toolset, opens it at **Read** only, or the tool's app is switched off. Click **Edit** on the key and raise the level, or check the **Tools** tab.

**The assistant is refused a change ("forbidden").** Your Next Exams role does not allow it. Ask an administrator to change your role on **Configuration → Roles**.
