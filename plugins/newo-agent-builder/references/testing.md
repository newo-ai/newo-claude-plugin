# Verification and review

Use the [operating rules](operations.md). Work within the agreed test scope and mark missing evidence as unverified.

## Sandbox and event results

Use a sandbox connector with `send_message`. Its default event is `user_message`. Start a new conversation by omitting `actor_external_id`. Use the returned value to continue. Match the actor and connector in `search_conversations` from `sent_at`, get the session ID from the act and read `get_session`. Trace logs by `external_event_id`. Poll for a bounded period without duplicating the message.

Check customer test mode, customer and project test number lists, and `session_test_mode` where permitted. Some custom handlers still have external effects. Match the actual subscription and arguments before sending actor or global events. An event ID supports correlation and provides no deduplication guarantee.

## Voice verification

Complete the [call opening checks](telephony.md#call-opening-checks) before an authorized test. Confirm with an agreed participant that the first words identified the AI, named whom it calls for on outbound calls, and disclosed any recording, transcription or monitoring. Verify timing with provider evidence. Include applicable returning callers, languages, retries and transfers. A sandbox transcript or a recording count cannot establish audible playback or timing. Leave the rollout pending if either remains uncertain.

## Session statistics

Specify customer, date range, time zone, channels and test exclusions. Page `list_sessions` from page 1. If responses truncate, reduce page size and repeat, or split the time window. Deduplicate session IDs and reconcile with the filtered total. State sample size, gaps and exclusions. A person can have several sessions.

Use `get_session` for the latest 200 messages and recording count. Use `search_conversations` for earlier events and `search_logs` for execution details. Respect restricted data. Review the opening, caller intent, evidence of each outcome, errors and escalation. Verify transactions against system evidence. Summarize findings without personal details. For consumption, use `get_customer_usage` for the same period. Distinguish billing-cycle totals from selected dates.

## Acceptance and support

For each issue, record the condition, expected result, actual result, evidence, severity, proposed fix and verification method. Repeat the original trigger after a change, plus a failure case and a duplicate-event case where relevant. Report verified results separately from hypotheses. A successful submission alone does not prove delivery.

For rollout, agree on critical criteria, test environment, customer acceptance, responsibilities and rollback. Use actual outcomes for sign-off. For external dependencies prepare an anonymized draft with business ID, timing, impact, relevant IDs, reproducible steps and requested action. Mark it “not sent.”
