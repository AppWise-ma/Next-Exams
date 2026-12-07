# Agent Skills

Agent Skills teach an AI assistant such as Claude how to work with Next Exams. A skill is a folder with instructions, reference pages and sometimes small scripts. The assistant reads it when your request needs it. With the skills, it follows the same steps and uses the same names as this documentation instead of guessing.

> **In short**
>
> - Five free skills, under the GPL licence, in the [Next Exams repository on GitHub](https://github.com/AppWise-ma/Next-Exams).
> - In Claude Code: two commands install all five.
> - In Claude.ai or Claude Desktop: upload each skill folder as a zip.

The skills use the open [Agent Skills](https://agentskills.io) format, so they also work in other AI tools that read that format.

---

## The five skills

| Skill | Use it to | Needs the MCP server |
| --- | --- | --- |
| **nextexams-mcp-workflows** | Work in Next Exams through the MCP server: build an exam from notes, work through the grading queue, finish grading and release results, write a results report, review weak questions, cohorts, certificates and access passes | Yes |
| **nextexams-exam-builder** | Design a diagnostic quiz, practice quiz, placement test or final exam: topics, question mix, sections or random draws, settings. It checks the plan before the exam is created | No, but it creates the exam when the MCP server is there |
| **nextexams-question-import** | Turn questions from Moodle, a spreadsheet, a Word document or another quiz tool into a file Next Exams imports (CSV, Aiken, GIFT, Moodle XML, QTI 2.1), and check the file before you import it | No |
| **nextexams-admin-guide** | Answer questions about installing, setting up and using Next Exams. It carries this whole documentation | No |
| **nextexams-troubleshooting** | Find out why a learner cannot start an exam, why a result, certificate or e-mail is missing, why an attempt is stuck, or why an import, webhook, REST API or MCP connection fails | No, but it can look things up through it |

### What you can ask

- **mcp-workflows**: "What is waiting to be graded?", "Write a results report for the Biology final", "Give these five people a pass of the Reading plan".
- **exam-builder**: "Make a 20-minute diagnostic quiz on algebra, five questions per topic", "Plan a final exam with random questions from the Chemistry bank".
- **question-import**: "Turn this Word document of questions into a file I can import" (attach the document), "Why did my Moodle import skip 12 questions?".
- **admin-guide**: "How do I let only one cohort take this exam?", "Where do I change the certificate e-mail?".
- **troubleshooting**: "A learner says the Start button does nothing", "Certificates are issued but the e-mail never arrives".

### Scripts in the skills

Two skills include small Python scripts. The assistant runs them on your computer, so it needs Python 3 where it runs. Claude Code and Claude.ai can run them; with other tools, check that they can run local scripts.

- **nextexams-exam-builder**: `validate_exam.py` checks an exam plan before it is created: a section holds questions or random draws, never both; a question appears only once; the closing date comes after the opening date.
- **nextexams-question-import**: `validate_import.py` reads an import file the way Next Exams does and lists each question with anything that would be refused or skipped. `questions_to_import.py` writes questions as a Moodle XML or CSV file.

## Install the skills

### Claude Code

Claude Code installs the skills as a plugin. Type these two commands in Claude Code:

```text
/plugin marketplace add AppWise-ma/Next-Exams
/plugin install next-exams@next-exams
```

The first command adds the Next Exams repository as a plugin marketplace. The second installs the plugin `next-exams`, which holds all five skills.

### Claude.ai and Claude Desktop

1. Open the `skills/` folder in the [Next Exams repository on GitHub](https://github.com/AppWise-ma/Next-Exams).
2. Download the folder of the skill you want, for example `nextexams-exam-builder`.
3. Zip the folder.
4. In Claude, open **Settings → Capabilities → Skills** and upload the zip.

Do this for each skill you want.

### Other AI tools

Copy the skill folders into your tool's skills folder, for example `.claude/skills/` or `.agents/skills/`, or the folder your tool's documentation names.

## Connect your site

The **nextexams-mcp-workflows** skill works on your real exams, so the assistant needs the [MCP Server](configuration/mcp-server.md):

1. Switch on the **MCP Server** app in **App Manager**. It is off on a new site.
2. Open **Configuration → MCP Server**. On the **Keys** tab, click **New key**, choose what the key may use, and click **Make key**. The quick choice **Build exams** is a good start.
3. Copy the key. It is shown once.
4. Add the server to your AI tool with the set-up shown on the **Connect** tab.

The assistant then acts as you, with your Next Exams role, and every change it makes can be undone on the **Changes** tab. The full walk-through is in [Get started with AI](working-with-ai/getting-started.md).

## Requirements

- Next Exams 6.5.0 or later for the MCP workflows. The other four skills work with any Next Exams 6.x version.
- For the MCP workflows, your site served over HTTPS (plain HTTP works only on a `localhost` or `.test` development site).

## Updates

New versions of the skills are published on GitHub. In Claude Code, update the plugin from its marketplace. Elsewhere, download the folders again.

## See also

- [AI features](ai.md)
- [MCP Server](configuration/mcp-server.md)
- [Get started with AI](working-with-ai/getting-started.md)
- [Import and export](features/import-export.md)
- [Next Exams product page](https://www.nextsoftware.dev/joomla-extensions/next-exams)
