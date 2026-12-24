# Connectors, webhooks and business actions

## Connector

1. Use `get_integrations` with the integration IDN to check field IDs, types, dependencies, supported commands and events. Use `get_connectors` with integration and connector IDNs for current values. Verify the action's source attribute before changing a derived setting.
2. Check for an existing connector before `create_connector`. New connectors start stopped. Use `update_connector` only for the agreed writable changes, preserving omitted values. Read back and compare with the original. For rollback, verify there were no competing changes and restore the affected fields only.
3. Starting or stopping uses `run_connector` with `is_run`. Phone or SMS setup may purchase a number. Updates can reach the provider immediately. Confirm status and independently test the intended outcome. Apply the [call checks](telephony.md#call-opening-checks) before enabling voice.

## Delete a connector

Identify the customer, integration, connector, dependent webhooks and possible number release. Confirm the destructive effects. Stop a running connector only within the authorized change and verify it stopped before `delete_connector`. Verify the connector and dependent webhooks are gone. Deletion is permanent.

## Action routing

- Incoming webhooks raise events by POST to a generated URL. The service stores `allowed_ips` without enforcing it. Outgoing webhooks deliver selected connector commands to an agreed HTTPS destination. Updating list fields replaces the full list. Inspect event subscriptions and payloads before enabling delivery.
- Session-ended CRM delivery uses separate fields. Verify `project_attributes_setting_session_ended_webhook_url`, the payload schema, approved authorization method and full session-end processing. Use minimal fields. End a fresh test conversation and verify the response and destination record.
- For `project_attributes_settings_platform_tools`, preserve other tools. Each tool needs `conditions` and `useConversationHistory`. Verify the actual handler for `send_event` or the destination, method and schema for `send_webhook`. Test a read before a write. Review ordered response actions and prevent duplicate writes across retries.
- Inspect `project_attributes_setting_calendar_event_integration`, `project_attributes_setting_booking_enabled` and the booking type. Verify a connected calendar, availability and request schema. Confirm details before booking once. Check for an existing booking after a timeout. If unavailable, explain that staff confirmation is pending.
- Staff reports, promotional email and SMS use separate permissions. Verify destination, approved content and consent before sending. Distinguish provider acceptance from recipient delivery. For an external MCP connection follow [newo-external-mcp](../skills/newo-external-mcp/SKILL.md).
