---
name: newo-external-mcp
description: Connect a Newo business to an external MCP service. Verify the connector, OAuth2 consent and access to the requested tools.
---

# External MCP connections

Use the user's language, defaulting to English. Follow the [operating rules](../../references/operations.md). Use Newo Customer MCP for these operations.

## Verify the connection

1. Confirm the business, server address, authorization method and permitted tools. For OAuth2, confirm the scopes and the person authorized to consent. Use the provider's secure interface for private values. Keys and tokens are not printed.
2. Check the MCP integration with `get_integrations` and inspect existing connections with `get_connectors`. Verify the address, authorization method and scopes against the live schema. If interactive consent or a required scope is unavailable or unverified, explain the gap and pause.
3. Reuse a compatible connector. For an agreed change, use `update_connector` with only the changed fields. Use `create_connector` for a new connection. Read back the result. If the user requested an active connection and the connector is stopped, use `run_connector` and check its status.
4. For a public service, headers or JWT, verify the requested access and report the result. Only interactive OAuth2 needs the consent flow below.

## Bind OAuth2 to the intended user

- Use a dedicated persona and actor for this connector. Reuse a verified pair or use `create_persona` and `add_persona_actor` with the MCP integration and the selected connector IDN. Verify both UUIDs and the binding with `get_persona`.
- Find the dedicated Newo project with `list_projects` or use `create_project` if needed. Follow the [version procedure](../../references/versions.md) for a Python WASM draft, read it back and activate it only when authorized.
- Follow the [runtime guide](../../references/runtime.md). Bind four queued events to the selected connector with explicit skill selection and synchronous entry points. For `init_mcp`, verify the actor, persona, integration and connector before sending `oauth2_start` through the SDK. Stop and report any mismatch. A separate handler for `oauth2_link`, `oauth2_success` and `oauth2_error` records only an execution marker.
- Restrict the project's MCP access to the approved tool names. Omitting the list permits every tool.

## Verify consent

1. For consent or renewal, use `send_agent_event` with the customer IDN, the dedicated actor UUID and the `init_mcp` event. Publication and global events lack the required actor context.
2. Verify the request in `search_logs` by `external_event_id`. In `search_conversations`, check `user_actor_id` and `user_persona_id`. Match results from `sent_at` to the same connector, actor and attempt, even if the result has a different event ID.
3. Share the consent link and expiry only with the authorized person. A link means consent is pending. Verify success through the corresponding event or confirmed catalog access. On error, report the code and cause.
4. If a result is uncertain, check saved state and events before retrying. Report the connector and project IDNs, version UUID, consent status and any verified catalog access.
