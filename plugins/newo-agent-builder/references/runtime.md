# Python runtime guide

Use Customer MCP to inspect projects and write authorized drafts. The Python SDK runs inside Newo. Verify the deployed SDK version, argument names and return types against the target project before relying on a wrapper.

## Handlers

- Trace the project includes, subscription, integration, connector, event, interrupt mode, skill selector and execution path. Check the consumer of each emitted event. Preserve other subscriptions when replacing a list.
- Register the `python_wasm` runner with the path of the Python entry file. Use synchronous `main()` without parameters. Validate `newo.arguments` inside the entry and return JSON-compatible values. Convert UUIDs at serialization boundaries. Use Python helpers for local logic and `newo.skills.call` for registered skills.
- A global event has no current user actor. Check `newo.is_global` before actor-dependent work. Use actor UUIDs for routing, persona UUIDs for persistent attributes and session UUIDs for session state. Check optional model fields and empty collections before use.
- `newo.acts.create_message` records an act. Channel delivery uses `newo.messages.send` with actor and session context. Connector commands use `newo.commands.send` with command, integration and connector IDNs. Verify authorization, destination and actual result before retrying.
- For generation, supply ordered GenerationBlock values. Preserve provider, model and prompt roles. Validate proposed tool calls and restrict external tools to the approved list. Streaming can already deliver output. Check for duplicate sends.
- In a migration, preserve defaults, empty values, state scope and serialization. Backfill and verify state before retiring a declaration. Check interruptions at safe points and propagate cancellation. Compare the original and new flow on valid, malformed, repeated and interrupted events. Verify actual downstream effects.

## SDK index

These are method names grouped by module. Their availability depends on the deployed runner. Destructive actions and purchases require separate authorization.

| Module | Methods |
| --- | --- |
| `newo.actors` | list, get, create, get_latest_message, update |
| `newo.acts` | get, get_triggered, create_message |
| `newo.agents` | get, update |
| `newo.personas` | get_current_agent, update_current_agent, get, create, update |
| `newo.users` | get_current, update_current |
| `newo.customers` | get_current, get_info, update_info |
| `newo.attributes` | get_customer, list_customer, set_customer, delete_customer, clear_customer, get_customer_metadata, set_customer_metadata, get_persona, set_persona, delete_persona, get_project, set_project, delete_project, get_project_metadata, set_project_metadata |
| `newo.states` | get, set |
| `newo.akb` | set, set_manual, update, delete, search_semantic, search_fuzzy |
| `newo.memory` | get |
| `newo.sessions` | get_current, persist_session_acts |
| `newo.similarity` | is_similar |
| `newo.events` | send_system |
| `newo.messages` | send |
| `newo.commands` | send |
| `newo.connectors` | get, set, create, delete |
| `newo.mcp` | get_tools |
| `newo.webhooks` | get, list, create, update, delete |
| `newo.time` | `newo.time.sleep` |
| `newo.generation` | generate, generate_stream, generate_structured |
| `newo.projects` | get_current, list, create, publish |
| `newo.registries` | list, list_modules, get_module |
| `newo.phone_numbers` | buy, add_to_pool, add_to_messaging_pool, link, release, validate |
