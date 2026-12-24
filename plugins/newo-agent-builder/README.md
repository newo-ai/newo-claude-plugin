# Newo Agent Builder

Create, configure, test and launch Newo AI receptionists and customer service agents from Claude. The plugin connects to Newo Customer MCP and includes ten skills and three commands.

## What people hear on a call

Every outbound call must open with the agent saying it is an AI calling on behalf of the named person or business. On inbound calls, the agent must identify itself as AI in its greeting. Everyone on the call must be told about any recording, transcription or monitoring before it starts, including anyone who joins after a transfer.

For example, an outbound agent that records and transcribes calls could say, “Hi, I’m an AI assistant calling on behalf of North Street Dental. This call will be recorded and transcribed for quality review.” The notice must match what the line actually does.

Newo delivers the spoken greeting. The plugin instructs Claude to check the active call flow and the notice before triggering a call or enabling a live route. If either is missing or cannot be verified, Claude must explain the gap and leave that action pending. A sandbox chat cannot verify what someone hears on the phone.

## What it does

- **Create an agent.** Give Claude your website or Google Maps link. Newo researches the business, creates it with an AI agent and a phone number, and Claude reports the agent number and portal link when provisioning finishes.
- **Configure.** Set business and persona attributes, languages, greetings, hours, transfers and reports, and run a health checkup of an existing agent.
- **Knowledge base.** Read, search, add and replace knowledge base topics and check which facts the agent retrieves.
- **Integrations and telephony.** Manage connectors, webhooks, voice and speech settings, SIP, call transfers and after-hours rollout.
- **Test and review.** Chat with the agent in the sandbox, review recent conversations, sessions and logs, and propose improvements you can verify.
- **Develop.** Write and review agent code and reusable Python WASM skills, and connect an external MCP server to an agent.
- **Roll out.** Plan acceptance criteria, rollout steps and draft support requests.

Available commands are `/newo-agent-builder:build-agent`, `/newo-agent-builder:agent-checkup` and `/newo-agent-builder:review-conversations`. Skills load on their own when your request matches them.

## Requirements

You need a Newo account with access to at least one business, or permission to create one. Sign up or ask your Newo administrator at [newo.ai](https://newo.ai).

## Install and connect Newo

In Claude Code, run the marketplace command.

```text
/plugin install newo-agent-builder --marketplace newo-ai/newo-claude-plugin
```

Open the MCP menu, select Newo and sign in through your browser. The OAuth callback uses local port 8765. In claude.ai or Cowork, open the plugin’s Connectors tab and sign in to Newo.

## Data and network access

The plugin provides written instructions and a remote MCP connection. It runs no local scripts or hooks and stores no customer data itself.

Claude uses your Newo sign-in to send requests to `https://api.newo.ai/api/v1/customer-mcp`. These can include business links, agent and connector settings, knowledge base topics and sandbox messages. Newo fetches the links you provide. Configured integrations can send data to other services.

For reviews, Claude can read only the sessions, transcripts and logs your account is authorized to access. Session details can include a recording count. The count does not give Claude access to the audio or establish that participants heard a notice. Restrictions on protected health information apply throughout the review. Keys and tokens are not printed.

Newo handles this data under its [Privacy Policy](https://newo.ai/privacy-policy) and [Terms of Service](https://newo.ai/terms-of-service).

## Actions with cost or live impact

- Creating a business in standard mode purchases a phone number. Claude confirms the source link with you before it creates one.
- Starting a phone or SMS connector for the first time may purchase a number.
- `send_agent_event` and `send_global_agent_event` can trigger flows that place real calls or send SMS and email. Claude needs your authorization for real calls, messages and changes to a live line. Your authorization is separate from the notice people hear on the call.

## Support

Email support@newo.ai or visit the [Newo help center](https://help.newo.ai/en/collections/17890660-support).

## License

MIT. See [LICENSE](LICENSE).
