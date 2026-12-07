# Next Exams in VS Code

VS Code (with GitHub Copilot in agent mode) connects to remote MCP servers.

## Add the server

Create `.vscode/mcp.json` in your workspace (or run **MCP: Add Server** from the Command Palette and choose *HTTP*). This is the set-up the **Connect** tab of **Configuration → MCP Server** gives:

```json
{
  "servers": {
    "nextexams": {
      "type": "http",
      "url": "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json",
      "headers": {
        "Authorization": "Bearer nxm_YOUR_KEY"
      }
    }
  }
}
```

To keep the key out of a file you commit, let VS Code ask for it once and store it securely:

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "nextexams-mcp-key",
      "description": "Next Exams MCP key",
      "password": true
    }
  ],
  "servers": {
    "nextexams": {
      "type": "http",
      "url": "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json",
      "headers": {
        "Authorization": "Bearer ${input:nextexams-mcp-key}"
      }
    }
  }
}
```

Start the server from the **Start** link above its entry, then open Copilot Chat in **Agent** mode and pick the Next Exams tools under the tools icon.
