# Voice checks and rollout

## Call opening checks

1. Trace the number, connector, active version and subscribed handlers for inbound calls, outbound events, callbacks, retries, returning callers and transfers. Verify the first utterance on every applicable path in each supported language. The customer field `project_representative_agent_voice_disclaimer_phrase` can supply a spoken notice. Verify where it actually plays.
2. Every outbound call must begin with the agent identifying itself as an AI and naming the person or business it represents. One example is “Hi, I’m an AI assistant calling on behalf of North Street Dental.” Inbound greetings must also identify the AI.
3. Verify what the agent, provider and transfer destinations record, transcribe or monitor. Each participant must hear an accurate notice before the activity begins, including anyone joining later. If recording starts on connection, resolve the timing before calling. An announcement played afterward is too late.
4. If any check fails or is unknown, explain the affected path, leave the call or launch pending and propose a correction. Once configuration is verified, use an authorized test destination to [verify the spoken opening](testing.md#voice-verification) before rollout.

## Numbers and transfers

Distinguish the public number, assigned agent number and staffed escalation lines. Check office hours, time zone, after-hours coverage and whether destinations forward back to the agent. Inspect `project_attributes_setting_transfer_call_enabled`, transfer criteria, phone numbers and destination format. Use a full international number or a supported PBX extension as appropriate. Confirm fallback and any additional charges.

Verify SIP transport, registration, allowed networks, outbound dialing, Caller ID, two-way audio, RTP and REFER independently. Use the provider's secure interface for sign-in. Check WebRTC provider and allowed origins on the actual voice connector. Share only a confirmed calling address.

## Rollout

Agree on the route, time window, fallback, rollback owner and stop condition. The line owner applies external forwarding. Mark unapplied work pending. After an authorized change, test from a different line and match the session and Caller ID. Verify the correct opening, two-way audio, transfers to a staffed destination, message handling and report receipt. A running connector alone proves none of these.

Review the first after-hours calls and resolve critical issues before a separate decision on daytime overflow or AI-first routing. For rollback, restore external routing separately from connector state to keep the line reachable. Verify the next inbound call.
