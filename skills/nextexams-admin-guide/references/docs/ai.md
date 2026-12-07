# AI features

Next Exams works with AI assistants such as Claude, Cursor and VS Code. The assistant acts as you, within your Next Exams role, and every change it makes can be undone.

## MCP server

The [MCP Server](integrations/mcp-server.md) app (from version 6.5.0) connects AI assistants to Next Exams through the Model Context Protocol (MCP). With an MCP key, an assistant can:

- build an exam from your notes, with its sections and questions;
- write questions for the question bank, with their answer keys;
- work through the grading queue with you and finish the grading;
- report on an exam's results and point out questions that are too hard or do not separate strong from weak learners;
- manage cohorts, certificates and access passes.

You choose per toolset what each key may do (**Off**, **Read** or **Read & write**), and a key never goes beyond its owner's role. Every change can be tried first as a dry run and undone for 30 days. Read [MCP Server](integrations/mcp-server.md) to switch it on and connect your AI tool.

## Agent Skills

Free, ready-made skills teach an AI assistant how to work with Next Exams. They are on [GitHub](https://github.com/AppWise-ma/Next-Exams), with the set-up guide for each AI tool.

| Skill | What it helps with |
|---|---|
| `nextexams-mcp-workflows` | Daily work over the MCP server: build an exam from notes, work through the grading queue, release results, report on results, review weak questions, cohorts, certificates and access passes |
| `nextexams-exam-builder` | Design a diagnostic quiz, practice quiz or graded exam, and check it before it is created |
| `nextexams-question-import` | Prepare question files from Moodle, a spreadsheet or a document (CSV, Aiken, GIFT, Moodle XML, QTI 2.1) and check them before you import |
| `nextexams-admin-guide` | Answer questions about installing, setting up and using Next Exams, from this documentation |
| `nextexams-troubleshooting` | Find out why a learner cannot start an exam, why a result, certificate or e-mail is missing, or why an attempt is stuck |

In Claude Code, install all five with two commands:

```
/plugin marketplace add AppWise-ma/Next-Exams
/plugin install next-exams@next-exams
```

In Claude.ai or Claude Desktop, download a skill folder from GitHub, zip it, and upload it in **Settings → Capabilities → Skills**. Other agents read the same `SKILL.md` folders.

The import and exam-builder skills work without the MCP server too: they write and check files you import, or plans you build in the Exam Studio.

## Coming soon

### AI-ready documentation

This documentation in formats AI assistants read easily, such as an `llms.txt` index and a plain Markdown copy of every page, so an assistant can answer questions about Next Exams accurately.

### AI help inside Next Exams

Assistance for repetitive, everyday tasks, directly in the Next Exams interface.

## Stay informed

New features are announced in the release changelog and in our news. If you have a use case you would like us to support, open a support ticket from your customer portal and tell us about it.
