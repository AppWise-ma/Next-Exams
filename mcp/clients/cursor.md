# Next Exams in Cursor

Cursor connects to remote MCP servers with headers directly.

## Add the server

Open **Cursor Settings → MCP → Add new global MCP server** (this edits `~/.cursor/mcp.json`), or create `.cursor/mcp.json` in a project, and add (this is the set-up the **Connect** tab of **Configuration → MCP Server** gives):

```json
{
  "mcpServers": {
    "nextexams": {
      "url": "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json",
      "headers": {
        "Authorization": "Bearer nxm_YOUR_KEY"
      }
    }
  }
}
```

The server shows a green dot in the MCP settings when it is connected, with the list of tools.

In a project file shared with others, use `"Authorization": "Bearer ${env:NEXTEXAMS_MCP_KEY}"` and let each person set `NEXTEXAMS_MCP_KEY`.

## Try it

In the Agent chat: "List the questions of the Fractions subject", or "Turn the questions in this Markdown file into bank questions under Biology".
