# Python runtime guide

Use Customer MCP to inspect projects and write authorized drafts. The Python SDK runs inside Newo. Verify the deployed SDK version, argument names and return types against the target project before relying on a wrapper.

## Handlers

- Trace the project includes, subscription, integration, connector, event, interrupt mode, skill selector and execution path. Check the consumer of each emitted event. Preserve other subscriptions when replacing a list.
- Register the `python_wasm` runner with the path of the Python entry file. Use a synchronous `main` entry point without parameters. Validate the SDK's `arguments` there and return JSON-compatible values. Convert UUIDs at serialization boundaries. Use Python helpers for local logic and the `call` method of the skills module for registered skills.
- A global event has no current user actor. Check the SDK's `is_global` flag before actor-dependent work. Use actor UUIDs for routing, persona UUIDs for persistent attributes and session UUIDs for session state. Check optional model fields and empty collections before use.
- The `create_message` method of the acts module records an act. For channel delivery, use `send` in the messages module with actor and session context. For connector commands, use `send` in the commands module with command, integration and connector IDNs. Verify authorization, destination and actual result before retrying.
- For generation, supply ordered GenerationBlock values. Preserve provider, model and prompt roles. Validate proposed tool calls and restrict external tools to the approved list. Streaming can already deliver output. Check for duplicate sends.
- In a migration, preserve defaults, empty values, state scope and serialization. Backfill and verify state before retiring a declaration. Check interruptions at safe points and propagate cancellation. Compare the original and new flow on valid, malformed, repeated and interrupted events. Verify actual downstream effects.

## SDK index

The table lists modules in the `newo` namespace and their methods. Their availability depends on the deployed runner. Destructive actions and purchases require separate authorization.

| Module | Methods |
| --- | --- |
| `actors` | list, get, create, get_latest_message, update |
| `acts` | get, get_triggered, create_message |
| `agents` | get, update |
| `personas` | get_current_agent, update_current_agent, get, create, update |
| `users` | get_current, update_current |
| `customers` | get_current, get_info, update_info |
| `attributes` | get_customer, list_customer, set_customer, delete_customer, clear_customer, get_customer_metadata, set_customer_metadata, get_persona, set_persona, delete_persona, get_project, set_project, delete_project, get_project_metadata, set_project_metadata |
| `states` | get, set |
| `akb` | set, set_manual, update, delete, search_semantic, search_fuzzy |
| `memory` | get |
| `sessions` | get_current, persist_session_acts |
| `similarity` | is_similar |
| `events` | send_system |
| `messages` | send |
| `commands` | send |
| `connectors` | get, set, create, delete |
| `mcp` | get_tools |
| `webhooks` | get, list, create, update, delete |
| `time` | sleep |
| `generation` | generate, generate_stream, generate_structured |
| `projects` | get_current, list, create, publish |
| `registries` | list, list_modules, get_module |
| `phone_numbers` | buy, add_to_pool, add_to_messaging_pool, link, release, validate |
