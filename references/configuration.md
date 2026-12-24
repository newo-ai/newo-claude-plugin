# Business setup and health

## Fields and scope

Use `search_customer_attributes` by IDN, group or title to discover fields on the selected customer. Read the full value and metadata with `get_customer_attribute`. Confirm read-only status, enum spelling, supported boolean format and nested JSON structure. Capture the original, check for concurrent changes, send the string value with `set_customer_attribute_value` and read back. Serialize JSON once. Use persona tools with the correct persona UUID. For [project attributes](versions.md#project-attributes), edit a draft.

Missing or read-only fields need investigation. Create a field only when requested and when a known consumer reads it. The `is_hidden` option controls field visibility in Newo and defaults to false. Explain changes to visibility. Deleting a field or persona requires explicit authorization. Deleting a persona also removes its actors.

## Setup

- Check the customer’s industry, services, exclusions, prices, hours, breaks, holidays, location and time zone. Preserve the assigned number. For an incorrect provisioned industry, draft a support request.
- Verify customer-specific fields such as `project_business_working_hours`, `project_attributes_products_and_services`, `project_attributes_current_specials`, `project_attributes_terms_and_conditions` and `project_attributes_faq`. Separate office hours from availability to take messages.
- Configure the voice and chat greetings separately. Verify the AI introduction and any participant notice with the [call opening checks](telephony.md#call-opening-checks). Check primary and restricted languages, phonetic business name and returning-caller greetings. Test each supported language.
- For staff reports, verify `project_attributes_setting_session_ended_report_enabled`, `project_attributes_setting_session_ended_full_processing_enabled`, the report content, criteria, destinations and test-mode overrides. Match report names exactly across content and criteria. Include only necessary data. Verify actual receipt after session completion.
- For bookings, confirm the intended calendar, owner, duration, availability, specialist, time zone and branch. For orders, check pickup or delivery details, inventory, prices and the order result. For regulated or sensitive services verify identity where needed and route requests outside the agreed scope to a person.

## Health check

Inspect without writing unless a fix was requested. Check the active version, connector status, external destinations, excluded languages, missing disclosure, unresolved placeholders, transfer loops and staffed escalation. Check test mode for both customer and session. Verify that each promised booking, report or notification has a handler and an observable result. Distinguish an empty field from an inaccessible one.

Prioritize risks to callers, data and transactions. Report evidence, missing checks, impact and the smallest corrective change. After an authorized fix, read it back, apply [initialization](versions.md) if required and repeat the failing case plus nearby scenarios.
