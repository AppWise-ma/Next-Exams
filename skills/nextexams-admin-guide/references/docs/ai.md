# AI features

Next Exams works with AI assistants such as Claude, Cursor and VS Code. An assistant can build exams, write questions, help you grade and report on results in your Joomla site. It acts as you, within your Next Exams role, and every change it makes can be undone.

> **In short**
>
> - Switch on the **MCP Server** app and make an MCP key: the assistant can then work in Next Exams.
> - Install the free **Agent Skills**: they teach the assistant how Next Exams works.
> - You choose what each key may do. Nothing is deleted, and every change can be tried first and undone.

## Available now

### MCP server

MCP (Model Context Protocol) is a standard way for AI assistants to use other software. The [MCP Server](configuration/mcp-server.md) app (from Next Exams 6.5.0) lets an assistant connect to your site with an **MCP key**. With it, an assistant can:

- build an exam from your notes, with its sections and questions;
- write questions for the question bank, with their answer keys;
- work through the grading queue with you, then finish the grading;
- write a results report, and point out questions that are too hard or do not separate strong from weak learners;
- manage cohorts, certificates and access passes.

### Agent Skills

Agent Skills are free instruction packs for AI assistants. They teach an assistant the steps and the names Next Exams uses, so it does not guess. There are five: daily work over the MCP server, designing exams, preparing question import files, setting up Next Exams, and finding the cause of a problem. Install all five in Claude Code with two commands. See [Agent Skills](agent-skills.md).

### REST API and webhooks

Automation platforms such as Zapier, Make and n8n, and AI agents that do not speak MCP, can use the [REST API](rest-api/getting-started.md), described in an OpenAPI file. They can also react to exam events, such as a graded attempt or an issued certificate, through signed [webhooks](webhooks/setup.md). See [n8n](integrations/n8n.md), [Zapier](integrations/zapier.md) and [Make](integrations/make.md).

## What you can ask

Copy one of these into your AI tool once it is connected:

```text
Build a 15-question quiz on fractions from these notes. Use the Fractions subject.
What is waiting to be graded in the Biology final?
Write a results report for the Safety induction exam.
Which questions in the Chemistry mock exam do not work well?
Give anna@example.com a pass of the "IELTS Reading - 30 days" plan.
```

The [Working with AI](working-with-ai/getting-started.md) guides walk through each task step by step:

- [Get started](working-with-ai/getting-started.md): connect Claude Code in ten minutes.
- [AI Exam Builder](working-with-ai/ai-exam-builder.md): from lesson notes to a ready exam.
- [Questions from documents](working-with-ai/question-bank-from-documents.md): turn a Word file, an old paper or a Moodle export into questions.
- [Diagnostic tests](working-with-ai/diagnostic-tests.md): find out which topic each learner needs.
- [Question variants](working-with-ai/question-variants.md): grow a pool for random draws.
- [AI grading](working-with-ai/ai-assisted-grading.md): proposed marks for essays, approved by you.
- [Results reports](working-with-ai/results-reports.md): how an exam went, in plain words.
- [Weak questions](working-with-ai/weak-questions.md): find and fix questions that do not work.
- [Learners and admin](working-with-ai/learners-and-admin.md): cohorts, passes and certificates by chat.
- [Safety and control](working-with-ai/safety-and-control.md): what an assistant can and cannot do.

## Safety

- **Keys.** Each person makes their own MCP key. The key acts as that person and can never do more than their Next Exams role allows.
- **Toolsets.** Per key, you set each area (exams, question bank, grading, results, cohorts, certificates, access passes) to **Off**, **Read** or **Read & write**.
- **Dry run.** Every change can be tried first: the assistant sees what would happen, and nothing is saved.
- **Undo.** Every change is listed on the **Changes** tab for 30 days, with an **Undo** button. Nothing is deleted through the assistant.
- **Off switch.** Switching the MCP Server app off in **App Manager** stops every assistant at once.

Read [Safety and control](working-with-ai/safety-and-control.md) for the details.

## What we are working on

### AI-ready documentation

This documentation in formats AI assistants read easily, such as an `llms.txt` index and a plain Markdown copy of every page, so an assistant can answer questions about Next Exams accurately.

### AI help inside Next Exams

Assistance for repetitive, everyday tasks, directly in the Next Exams interface.

## Stay informed

New features are announced in the release changelog and in our news. The skills and the MCP set-up guides are in the [Next Exams repository on GitHub](https://github.com/AppWise-ma/Next-Exams). Next Exams itself is on its [product page](https://www.nextsoftware.dev/joomla-extensions/next-exams). If you have a use case you would like us to support, open a support ticket from your customer portal and tell us about it.
