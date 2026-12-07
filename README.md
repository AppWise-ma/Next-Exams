# Next Exams: AI tools for the Joomla exam builder

**Next Exams** is an exam and assessment builder for Joomla 4.4, 5 and 6. It keeps a question bank of sixteen question types, builds exams in the Exam Studio, runs them for signed-in learners and guests, grades them, and issues certificates. The package also includes exam parts with reading passages and timers, listening and speaking tests, score scales, cohorts, access passes, live monitoring, analytics, LTI 1.3, a REST API and webhooks.

This repository holds the **AI tooling** for Next Exams: its MCP server set-up and ready-made Agent Skills. With them, Claude, Cursor, VS Code and other AI assistants can work with your exams. The Next Exams extension itself is sold and downloaded at **[nextsoftware.dev](https://www.nextsoftware.dev/joomla-extensions/next-exams)**. Try it first on the [live demo](https://demo.nextsoftware.dev/next-exams).

![The Exam Studio in Next Exams: the outline of sections and questions on the left, the open question in the middle, and its settings on the right](assets/next-exams-studio.png)

> Ask your AI assistant "build a 15-question quiz on fractions from these notes", "what is waiting to be graded?", "write a results report for the Biology final" or "which questions in this exam do not work?". It does the work in your Joomla site, as you, within your Next Exams role.

---

## What is in here

| Folder | What it is |
|---|---|
| [`mcp/`](mcp/README.md) | How to connect each AI client to your site's Next Exams MCP server (Claude Code, Claude Desktop, Cursor, VS Code, Windsurf, and others) |
| [`skills/`](skills/) | Agent Skills that teach an assistant to work with Next Exams (see below) |
| [`docs/tools.md`](docs/tools.md) | Every MCP tool, prompt and resource, with its arguments |
| [`schemas/`](schemas/) | The exam and question formats the MCP tools take (JSON Schema), and the question CSV import columns |
| [`examples/`](examples/) | Question files in every import format, and exams ready to create over MCP |
| [`.claude-plugin/`](.claude-plugin/) | Makes this repository a Claude Code plugin marketplace |

## Skills

| Skill | Use it to |
|---|---|
| [`nextexams-mcp-workflows`](skills/nextexams-mcp-workflows/SKILL.md) | Work with Next Exams over MCP: build an exam from notes, work through the grading queue, write a results report, review weak questions, release results, manage cohorts, certificates and passes |
| [`nextexams-exam-builder`](skills/nextexams-exam-builder/SKILL.md) | Design a quiz, diagnostic test, placement test or final exam: topics, question mix, sections or random draws, settings; then create it over MCP or hand it over as a plan |
| [`nextexams-question-import`](skills/nextexams-question-import/SKILL.md) | Turn questions from Moodle, a spreadsheet, a Word document or another system into a file Next Exams imports (CSV, Aiken, GIFT, Moodle XML, QTI 2.1), and check it before the import |
| [`nextexams-admin-guide`](skills/nextexams-admin-guide/SKILL.md) | Install and configure Next Exams: roles, the App Manager, access gates, cohorts, notifications, scheduled tasks, languages, the MCP server, the REST API, webhooks and LTI |
| [`nextexams-troubleshooting`](skills/nextexams-troubleshooting/SKILL.md) | Find and fix problems: a learner cannot start an exam, a result or certificate is missing, e-mails not sent, an attempt stuck in progress, MCP connection errors |

Skills follow the open [Agent Skills](https://agentskills.io) format, a folder with a `SKILL.md`, so they work in Claude Code, Claude.ai and any agent that reads that format.

## Install

### Claude Code (plugin)

```
/plugin marketplace add AppWise-ma/Next-Exams
/plugin install next-exams@next-exams
```

This installs all five skills. Then connect your site (next section).

### Claude.ai and Claude Desktop

Download a skill folder from [`skills/`](skills/), zip it, and upload it in **Settings → Capabilities → Skills**.

### Other agents

Copy the skill folders you want into your agent's skills directory (for example `.claude/skills/`, `.agents/skills/` or the folder your tool documents).

## Connect your site (MCP)

1. In Joomla, switch on the **MCP Server** app: **App Manager** in Next Exams (the grid button; in full-screen mode, the last item of the menu). It is off on a new site.
2. Open **Configuration → MCP Server**. On the **Keys** tab, click **New key**, set each toolset to **Off**, **Read** or **Read & write** (or use a quick choice: **Read only**, **Build exams** or **Everything I may**), click **Make key**, and copy the key. It starts with `nxm_` and is shown once.
3. Add the server to your AI client. For Claude Code:

   ```
   claude mcp add --transport http nextexams "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" --header "Authorization: Bearer nxm_YOUR_KEY"
   ```

Set-up for every client is in [`mcp/`](mcp/README.md). The key acts as you: the assistant can do only what your Next Exams role allows, and gets only the tools of the toolsets the key opens. Every change it makes can be tried first as a dry run, and undone on the **Changes** tab of the MCP Server page.

## Requirements

- Next Exams **6.5.0** or later on Joomla 4.4, 5 or 6, PHP 8.1+, MySQL or MariaDB
- The site served over HTTPS (plain HTTP works only on `localhost` and `.test` development sites)
- The skills that do not need MCP (exam builder, question import, admin guide, troubleshooting) work with any Next Exams 6.x version; the import formats are those of 6.4 and later

## Links

- Product page and download: [nextsoftware.dev/joomla-extensions/next-exams](https://www.nextsoftware.dev/joomla-extensions/next-exams)
- Live demo: [demo.nextsoftware.dev/next-exams](https://demo.nextsoftware.dev/next-exams)
- Documentation: [nextsoftware.dev/documentation/next-exams](https://www.nextsoftware.dev/documentation/next-exams), including the [MCP Server](https://www.nextsoftware.dev/documentation/next-exams/configuration/mcp-server) page
- Changelog: [nextsoftware.dev/changelogs/next-exams](https://www.nextsoftware.dev/changelogs/next-exams)
- Joomla Extensions Directory: [Next Exams on the JED](https://extensions.joomla.org/extension/living/education-a-culture/next-exams/)
- Support: open a ticket from your customer portal on nextsoftware.dev

## License

The contents of this repository (skills, scripts, schemas, examples and documentation) are released under the GNU General Public License v2.0, see [LICENSE](LICENSE). Next Exams itself is a commercial Joomla extension by NextSoftware, a brand of AppWise.
