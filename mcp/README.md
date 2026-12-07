# Connect an AI client to Next Exams (MCP)

Next Exams 6.5.0 and later include an **MCP server**: an endpoint of your own Joomla site that AI clients reach with the [Model Context Protocol](https://modelcontextprotocol.io). It is a remote server (Streamable HTTP), so nothing has to be installed next to the AI client.

## 1. Switch it on

In Joomla, open **App Manager** in Next Exams (the grid button; in full-screen mode, the last item of the menu) and switch on **MCP Server**. It is off on a new site. It works without the other apps; its tools for results, cohorts, certificates and access passes show only while the **Analytics & Reports**, **Cohorts & Enrollment**, **Certificates** and **Access Passes** apps are on.

## 2. Make an MCP key

Open **Configuration → MCP Server**. You see it while the app is on and your role may view API tokens. On the **Keys** tab, click **New key**:

- **Name**: which assistant uses it, for example "Claude on my laptop".
- **What the assistant may use**: set each toolset to **Off**, **Read** or **Read & write**. **Read** opens the toolset's read tools; **Read & write** opens all of them. A level your role does not allow is greyed out. A **Quick choice** sets them all at once:
  - **Read only**: every toolset you may read, at **Read**.
  - **Build exams**: **Exams** and **Question bank** at **Read & write**, the rest at **Read**.
  - **Everything I may**: every toolset at the highest level your role allows.
- **Expires**: in 30 days, in 90 days (the default), in a year, or never.

Click **Make key**. The key (`nxm_` followed by 64 characters) is shown **once**, with the ready-made set-up for each AI tool filled in with it. Copy what you need, then click **I have copied it**. Anyone who has the key can act as you within its toolsets, so keep it as safe as a password.

The toolsets are:

| Toolset | Read | With Read & write |
|---|---|---|
| Account and history | who the key acts as, your time zone and today's date; the changes made with your keys | undo one of them |
| Exams | list exams, read an exam with its settings and sections | create an exam, change its settings and sections, publish or unpublish it |
| Question bank | list questions, read a question with its answer key; list subjects | create, change and retire questions; create a subject |
| Attempts and grading | list attempts, the grading queue, read an attempt with every answer | mark an answer, finish the grading of an attempt |
| Results (Analytics & Reports app) | an exam's results overview, item analysis | |
| Cohorts (Cohorts & Enrollment app) | list cohorts | create a cohort, add members |
| Certificates (Certificates app) | list issued certificates | revoke a certificate |
| Access passes (Access Passes app) | pass plans and passes | give, extend and revoke a pass |

**Account and history** is not a choice in the dialog: every key gets its read tools, and undo comes with a key that may write somewhere.

MCP keys work only on the MCP server. The REST API has its own keys (**API Tokens**, `nxk_`), and a key of one kind is refused by the other.

## 3. Add the server to your client

Your server address is shown on the **Connect** tab. It looks like this:

```
https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json
```

The client sends the key in a header with every request:

```
Authorization: Bearer nxm_YOUR_KEY
```

The **Connect** tab gives the set-up for each client with your address filled in. Step-by-step set-up:

- [Claude Code](clients/claude-code.md)
- [Claude Desktop](clients/claude-desktop.md)
- [Cursor](clients/cursor.md)
- [VS Code (GitHub Copilot)](clients/vscode.md)
- [Windsurf](clients/windsurf.md)
- [Other clients](clients/other.md)

## 4. Check it works

Ask the assistant "who am I in Next Exams?". It calls `whoami`, which answers your name, your Next Exams role, your time zone, today's date there and the permissions the key holds. Then try a read tool: "list my exams".

## What the assistant can do

See [the tool reference](../docs/tools.md). A tool the key does not open is not offered at all: at **Read** only the toolset's read tools are offered. Tools of an app that is switched off are not offered either.

The assistant **acts as you**. It can do only what your Next Exams role allows, and only with the tools the key opens. A Viewer's assistant cannot change a question, and no key goes beyond its owner's role. If your role loses a permission later, the key loses the tools that need it. E-mails, webhooks, certificates and LMS grade passback run exactly as if you had made the change in Next Exams.

- **Dry run.** Every write tool takes `dry_run`: the change is run, reported and rolled back. Nothing is saved, and no e-mail or webhook goes out.
- **Two people at once.** A change sent with an out-of-date copy of an exam or question is refused (`CONFLICT`), so an assistant never overwrites someone else's newer change.
- **Answered questions are protected.** Changing the answer of a question learners have already answered makes a new version, used by the exams you name; old attempts keep being graded against the old one.
- **Nothing is deleted.** A question is retired, a certificate revoked, a pass revoked.
- **Undo.** Every write answers a `change_id`. The **Changes** tab on the MCP Server page lists what assistants changed with your keys, with **Undo**; an assistant can do the same with `changes_list` and `change_undo`. Changes are kept for 30 days. Two things cannot be undone: finishing the grading of an attempt (the e-mails and certificates have gone out) and a new version of an answered question.

The server also offers five prompts that many clients show as commands: **Build an exam from notes**, **Work through the grading queue**, **Results report**, **Review weak questions** and **Import questions from text**.

## Change, switch off or revoke a key

- **Edit** renames a key or changes its toolsets. The key itself stays the same, so the assistant keeps working with the new choice.
- To stop a key for a while, click **Edit** and switch off **Switched on**.
- **Revoke** stops it for good. Every assistant that uses it loses access at once. The key stays in the list, marked revoked.
- A Super User can switch on **Show everyone's** on the **Keys** tab and change or revoke any key.

A key also stops working when it expires, when its owner's Joomla account is blocked, and while the MCP Server app is switched off.

## Security

- Only a fingerprint (SHA-256) of each key is stored on the site. The key itself is shown once.
- The server answers only over HTTPS (plain HTTP only on `localhost` and `.test` sites), refuses requests sent from another website's page (it checks the `Origin` header), bodies larger than 1 MB and batches of more than 10 calls.
- Limits, set by a Super User on the **Settings** tab (defaults shown): under **Rate limits per key**, **Requests per minute** 120 and **Changes per minute (write tools)** 30 (0 = no limit). Under **Wrong keys**, **Wrong keys allowed from one address** 10 and **Within (minutes)** 15: after that many wrong keys within that time, the address is refused for every request, a good key included, until the time is over. **Allowed addresses** can limit the server to some addresses or ranges (CIDR), one per line.
- The **Health** tab (Super Users) shows whether the app is on, the site is served over HTTPS, and the database supports dry runs.

## When it does not work

| Message | What to do |
|---|---|
| `Missing MCP key` | The `Authorization` header did not reach Joomla. Some hosts strip it: send the key in an `X-NextExams-Token: nxm_…` header instead. |
| `Invalid or expired MCP key.` | The key was not copied in full (it has 68 characters and starts with `nxm_`), it belongs to another site, it expired, was revoked or switched off, or it is an API token (`nxk_`) made for the REST API. |
| `The key owner account cannot sign in.` / `The key owner may not manage Next Exams.` | The owner's Joomla account is blocked, or lost access to Next Exams. |
| `The MCP server is not available` (HTTP 404) | The MCP Server app is switched off. Someone allowed to change the settings switches it on in **App Manager**. |
| `HTTPS is required.` | Use the site's `https://` address. |
| `This address may not use the MCP server` | A Super User set **Allowed addresses** in **Settings**, and your address is not in the list. |
| `Too many requests` | The key went over its rate limit, or the address sent too many wrong keys. Wait the number of seconds the answer gives. |
| The assistant cannot find a tool | The key does not open that toolset, or opens it at **Read** only, or the tool's app is off. Click **Edit** on the key and raise the level. |
| `FORBIDDEN` on a call | Your Next Exams role does not allow it. An administrator changes roles on **Configuration → Roles**. |

Full documentation: [MCP Server](https://www.nextsoftware.dev/documentation/next-exams/configuration/mcp-server) on nextsoftware.dev.
