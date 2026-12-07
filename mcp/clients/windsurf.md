# Next Exams in Windsurf

## Add the server

Open **Windsurf Settings → Cascade → MCP Servers → View raw config** (`~/.codeium/windsurf/mcp_config.json`) and add (this is the set-up the **Connect** tab of **Configuration → MCP Server** gives):

```json
{
  "mcpServers": {
    "nextexams": {
      "serverUrl": "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json",
      "headers": {
        "Authorization": "Bearer nxm_YOUR_KEY"
      }
    }
  }
}
```

Save, then press **Refresh** in the MCP panel. The Next Exams tools appear in Cascade.
