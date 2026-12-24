# Newo Agent Builder

Build, configure, test and launch Newo voice and chat agents from Claude. The [plugin guide](plugins/newo-agent-builder/README.md) covers the ten skills, three commands, Newo sign-in, data access, AI caller identification and recording notices.

## Newo access

Use your Newo account in the MCP menu in Claude Code or the Connectors tab in Claude and Cowork. The public OAuth client uses PKCE and local port 8765 for the callback.

## Repository layout

- [plugins/newo-agent-builder](plugins/newo-agent-builder) contains the entire plugin. Its skills use the connected Customer MCP schemas and the short guides included in that folder.
- [Reference material](references/capabilities.md) includes the [tool inventory](references/tool-inventory.json), [attribute examples](references/attribute-catalog.json), [acceptance scenarios](references/use-cases.json), [Python SDK](references/python-actions.md), [development examples](references/agent-development.md) and [OAuth2 project template](references/agent-mcp-client.md). These resources are for maintainers. They are outside the distribution and the plugin does not fetch them.
- The marketplace manifest and GitHub review ownership stay at the repository level.

## Release a version

Update the version in the plugin manifest. Use Claude’s strict validation for the marketplace and the directory profile for the plugin. Stage the release files before running the [package checks](tests/check_package.py), which read the Git index.

Publish only the committed plugin folder to `newo/claude-directory`. Check that the branch root matches the plugin folder in the source commit. In the developer portal, track that branch with the plugin path left empty. The marketplace points to the same folder in the source repository.
