# Get started

Connect Claude to Next Exams in about ten minutes, so an AI assistant can build exams, write questions and help with grading on your Joomla site. This page uses Claude Code; other AI tools work the same way with their own set-up.

> **What you need**
>
> - Next Exams 6.5.0 or later, on a site served over HTTPS.
> - A Next Exams role that may see **API tokens**, to open the MCP Server page.
> - Claude Code (or another AI tool that speaks MCP) on your computer.

Two words first:

- **MCP** (Model Context Protocol) is a standard way for AI assistants to use other software. Next Exams has an MCP server: the assistant calls it to read and change exams, questions and attempts.
- **Agent Skills** are instruction packs for the assistant. They teach it the steps and the names Next Exams uses.

## Step 1: switch on the MCP Server app

1. In Next Exams, click **App Manager**.
2. Find **MCP Server** and switch it on. It is off on a new site.
3. Save.

## Step 2: make an MCP key

The key is what lets the assistant in. It acts as you, and can never do more than your Next Exams role allows.

1. Open **Configuration → MCP Server**.
2. On the **Keys** tab, click **New key**.
3. **Name**: for example `Claude on my laptop`.
4. Under **What the assistant may use**, choose what the key opens. To start, click the quick choice **Build exams**: **Exams** and **Question bank** at **Read & write**, everything else at **Read**.
5. **Expires**: keep **in 90 days**.
6. Click **Make key**.
7. Copy the key now. It starts with `nxm_` and is shown only once. Then click **I have copied it**.

*The New MCP key dialog. Each toolset is Off, Read or Read & write; the quick choices set them all at once.*

Keep the key as safe as a password: anyone who has it can act as you within its toolsets.

## Step 3: add the server to Claude Code

1. On the MCP Server page, open the **Connect** tab and paste your key into the field. The set-up for Claude Code, Claude Desktop, Cursor, VS Code and Windsurf is filled in for you. The key stays in your browser.
2. Copy the Claude Code command and run it in a terminal. It looks like this:

```text
claude mcp add --transport http nextexams "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" --header "Authorization: Bearer nxm_YOUR_KEY"
```

3. Start Claude Code and type `/mcp`. **nextexams** should be listed as connected.

## Step 4: install the skills

In Claude Code, type:

```text
/plugin marketplace add AppWise-ma/Next-Exams
/plugin install next-exams@next-exams
```

This installs the five Next Exams skills from the [Next Exams repository on GitHub](https://github.com/AppWise-ma/Next-Exams). What each one does: [Agent Skills](../agent-skills.md).

## Step 5: your first asks

Start with something that only reads, so you can see how it works:

```text
Who am I in Next Exams, and what may this key do?
List my five newest exams with their number of questions.
What is waiting to be graded?
```

Then try a first change. The assistant shows you its plan and waits for your go-ahead before it saves anything:

```text
Make a 10-question practice quiz on the water cycle for 12-year-olds.
Use the Science subject. Show me the questions first.
```

Next steps:

- [AI Exam Builder](ai-exam-builder.md): from notes to a ready exam.
- [AI grading](ai-assisted-grading.md): proposed marks you approve.
- [Results reports](results-reports.md): how an exam went, in plain words.

## Check and undo

- Ask for a **dry run** when you are unsure: "Do a dry run first." The assistant then sees what would happen, and nothing is saved.
- Every change is listed on the **Changes** tab of the MCP Server page, with an **Undo** button, for 30 days. You can also ask: "Undo your last change."
- Nothing is deleted through the assistant. A new exam is created unpublished; you publish it when you are ready.

More in [Safety and control](safety-and-control.md).

## If it does not connect

| Problem | What to do |
|---|---|
| "Missing" or "invalid" key | Copy the whole key again (68 characters, starting with `nxm_`). Some hosts drop the `Authorization` header: use an `X-NextExams-Token` header instead |
| The address answers "not found" | The MCP Server app is off. Switch it on in **App Manager** |
| "HTTPS is required" | Use your site's `https://` address |
| A tool is missing | The key does not open that toolset, or the app it belongs to is off. Edit the key |

All error messages: [MCP Server troubleshooting](../configuration/mcp-server.md#troubleshooting).

## Related pages

- [MCP Server](../configuration/mcp-server.md): keys, settings and every tool
- [Agent Skills](../agent-skills.md)
- [AI features](../ai.md)
