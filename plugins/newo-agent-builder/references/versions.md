# Project versions and initialization

Use [operating rules](operations.md) for authorizations, data and call checks. Record the original deployment before changing it. Resolve every project separately.

## Identify the active version

Read `list_projects` for the customer. Save `active_project_version_id`, `active_registry_module` and `registry_item`. A registry version can be absent from local versions. An unpinned module follows the latest published release, and the saved UUID describes the last activation. Match that UUID to the intended release and check access. A missing or unreadable version leaves the source unverified.

Use `read_project_version_files` first for the tree, then with `path` for each file. Read the project manifest and follow its includes. Check flow subscriptions, skill entries and affected consumers. The including file takes precedence. Replacing a list can affect other subscriptions.

## Project attributes

An IDN beginning with `project_` can still be a customer attribute. Find the actual definition before editing. Project definitions, including the static test phone list `project_attributes_setting_test_mode_phone_numbers_static`, live in version files. Confirm type, constraints, current value and format. Preserve unrelated definitions. For customer and persona fields use [configuration](configuration.md).

## Draft and activate

1. For an existing project, pass the verified source UUID as `source_project_version_id` to `create_project_version`. Omitting it creates an empty project file. Switching from a registry module to a local fork changes how future updates arrive. Explain and confirm that impact.
2. Read the complete draft file before replacing it. If the result is truncated, obtain the full content or stop the write. Send complete changed files in `write_project_version_files`. Use `delete_paths` only for authorized removals. Read back the draft and check the exact diff.
3. `publish_project_version` validates and publishes a read-only version without activating it. `activate_project_version` can validate, publish and activate a draft in one step. Activate only in scope and check the resulting version or attachment with `list_projects`.
4. Reactivating the current UUID reruns initialization. Check the subscription to `project_publish_finish` before doing this. Verify the returned `external_event_id` in `search_logs` and test a new session. Routine customer attribute saves need initialization only when the flow reads them at startup.

## Restore

Restore a previous local version with `activate_project_version`. For a registry deployment, use `activate_registry_module` with the saved registry, module and customer project. Omit `version` for latest or supply the original pinned version. Verify the attachment, initialization and behavior. Rolling back code cannot undo delivered messages, charges or other completed actions.
