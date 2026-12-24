# Newo Agent Builder

Build, configure, test and launch Newo voice and chat agents from Claude. The [plugin guide](plugins/newo-agent-builder/README.md) covers the ten skills, three commands, Newo sign-in, data access, AI caller identification and recording notices.

## Install from this marketplace

In Claude Code, run the following commands.

```text
/plugin marketplace add newo-ai/newo-claude-plugin
/plugin install newo-agent-builder@newo
```

Open `/mcp`, choose Newo and sign in. The public OAuth client uses PKCE and local port 8765 for the callback. In claude.ai and Cowork, sign in through the plugin’s Connectors tab.

## Repository layout

- [plugins/newo-agent-builder](plugins/newo-agent-builder) is the complete installable plugin. Its skills use the connected Customer MCP schemas and the short guides included in that folder.
- [Reference material](references/capabilities.md) includes the [tool inventory](references/tool-inventory.json), [attribute examples](references/attribute-catalog.json), [acceptance scenarios](references/use-cases.json), [Python SDK](references/python-actions.md), [development examples](references/agent-development.md) and [OAuth2 project template](references/agent-mcp-client.md). These resources are for maintainers. They are outside the distribution and the plugin does not fetch them.
- The marketplace manifest and GitHub review ownership stay at the repository level.

## Release a version

Update the version in the plugin manifest and validate the working tree. Stage intended files before running the package check, which reads the Git index.

```sh
claude plugin validate --strict .
claude plugin validate --strict --profile directory ./plugins/newo-agent-builder
python3 tests/check_package.py
```

The existing Claude Directory submission expects a plugin at the repository root. Publish only the committed plugin folder to the distribution branch. From the source commit for the release, run the following command.

```sh
git subtree push --prefix=plugins/newo-agent-builder origin codex/claude-directory
```

In the developer portal, track `codex/claude-directory` with the plugin path left empty. The branch contains only the plugin. For marketplace installs, the repository’s marketplace manifest points directly to the same folder.
