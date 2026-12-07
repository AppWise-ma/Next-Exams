# Next Exams in Claude Code

[Claude Code](https://claude.com/claude-code) connects to remote MCP servers directly.

## Add the server

In a terminal, with your own address and MCP key (this is the command the **Connect** tab of **Configuration → MCP Server** gives):

```
claude mcp add --transport http nextexams "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" --header "Authorization: Bearer nxm_YOUR_KEY"
```

Add `--scope user` to use it in every project, or `--scope project` to share it with your team through `.mcp.json` (then keep the key out of the file, see below).

Check it with `/mcp` inside Claude Code: `nextexams` should be listed as connected, with its tools.

## Keep the key out of a shared file

For a project-wide `.mcp.json`, read the key from an environment variable:

```json
{
  "mcpServers": {
    "nextexams": {
      "type": "http",
      "url": "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer ${NEXTEXAMS_MCP_KEY}" }
    }
  }
}
```

and set `NEXTEXAMS_MCP_KEY` in each person's own environment. Each person uses their own MCP key, so each acts as themselves, within their own Next Exams role.

## Add the skills

```
/plugin marketplace add AppWise-ma/Next-Exams
/plugin install next-exams@next-exams
```

## Try it

- "Who am I in Next Exams, and what may this key do?"
- "What is waiting to be graded?"
- "Build a 10-question quiz on photosynthesis from these notes: …"
- "Write a results report for the Biology final."
- Use the server's prompts: type `/` and look for `mcp__nextexams__build_exam_from_notes`, `mcp__nextexams__grading_queue`, `mcp__nextexams__results_report`, `mcp__nextexams__item_review` and `mcp__nextexams__import_questions`.
