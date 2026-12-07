# Safety and control

This page explains how you stay in control when an AI assistant such as Claude works in Next Exams through the MCP server: what it may do, how to check a change before it is saved, how to undo it, and how to stop an assistant at once.

> **In short**
>
> - The assistant acts as you, and can never do more than your Next Exams role allows.
> - Each key opens only the toolsets you choose, at **Read** or **Read & write**.
> - Ask for a dry run to see a change before it is saved.
> - Every change is listed for 30 days with an **Undo** button.
> - Nothing is deleted through the assistant.

## Who is the assistant?

Each **MCP key** belongs to one person, and the assistant acts as that person:

- It can only do what your Next Exams role allows. A Viewer's assistant cannot change a question. If your role loses a permission later, the key loses the tools that need it.
- E-mails, webhooks, certificates and LMS grades follow exactly as if you had made the change yourself.
- What it changes is recorded under your name.

## What can a key open?

When you make a key, you choose a level for each **toolset** (a group of tools):

| Level | What the assistant may do |
|---|---|
| **Off** | Nothing in that toolset |
| **Read** | Look things up |
| **Read & write** | Look things up and make changes |

The toolsets are **Exams**, **Question bank**, **Attempts and grading**, **Results**, **Cohorts**, **Certificates** and **Access passes**. Give each key only what it needs: a key for writing questions does not need **Attempts and grading**. You can change a key's toolsets later on the **Keys** tab.

A tool whose app is switched off in **App Manager** is hidden from every key. Switch the **MCP Server** app off and every assistant stops at once; keys and history are kept for when you switch it back on.

## How do I check a change before it is saved?

Ask for a **dry run**: "do a dry run first". The assistant then gets the full result of the change, the same checks and the same refusals, and nothing is saved. During a dry run no e-mail, webhook or LMS grade is sent.

A well-behaved assistant also shows you its plan and waits for your go-ahead before any change. The Next Exams skills tell it to.

## How do I undo a change?

1. Open **Configuration → MCP Server**, tab **Changes**. It lists what assistants changed with your keys, newest first, for 30 days. A Super User sees everyone's.
2. Click **Undo** next to the change.

*The Changes tab. Each change the assistant made has its own Undo button.*

You can also ask the assistant: "undo your last change".

Undo is refused when someone has changed the same thing since, so a later change is never lost. Two changes cannot be undone:

- **finishing the grading of an attempt**: the result e-mail, the certificate and the webhooks have gone out;
- **a new version of an answered question**.

Undoing something new (an exam, a question, a cohort) unpublishes it; it is not deleted.

## Can the assistant delete things?

No. Nothing is deleted through the assistant:

- a question is **retired**: it is no longer used in new attempts, and old attempts keep it;
- a certificate is **revoked**, not removed;
- a pass is **revoked**, not removed.

Deleting stays a job for a person in the admin.

## Where do answer keys and learners' data go?

- **Answer keys** are read only through the question tools, which need the question bank permission. Nothing else the assistant reads holds them.
- **Personal data** (names, e-mail addresses, learners' answers) is marked as personal in what the server returns, so AI tools that care can treat it with care. It still goes to the AI service you use when the assistant reads it. Ask only for what you need, and check your institution's rules.

## Can two people change the same thing at once?

The assistant reads an item before it changes it. If someone else saves the item in between, the assistant's change is refused, and it reads the item again. It never overwrites a newer change without knowing.

## How do I stop a key?

On the **Keys** tab:

- **switch a key off** for a while, and on again later;
- **Revoke** it to stop it for good: every assistant that uses it loses access at once;
- every key has an **expiry date**: in 30 days, in 90 days (the default), in a year, or never.

A key also stops working when its owner's Joomla account is blocked. Only a fingerprint of each key is stored, so a copy of the database gives nobody access.

A Super User can also set rate limits and allowed addresses on the **Settings** tab. See [MCP Server: settings and security](../configuration/mcp-server.md#settings-and-security).

## What stays manual?

The assistant cannot do these; they stay in the Exam Studio or the admin:

- upload pictures, listening audio or certificate designs;
- build exam parts with passages and timers, score scales or blueprints;
- write cloze, EMQ, speaking or visual questions;
- set access rules, access codes, pause, cooldown, integrity or full-screen options;
- issue a certificate by hand, or make pass plans;
- listen to speaking answers;
- delete anything.

## Related pages

- [MCP Server](../configuration/mcp-server.md)
- [Get started](getting-started.md)
- [Roles and permissions](../configuration/roles-and-permissions.md)
- [Security and privacy](../configuration/security-and-privacy.md)
