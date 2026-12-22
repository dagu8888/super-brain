# Service Account and API Key Setup

## Map the whole chain before asking the user for anything

- Write the full chain as a short checklist before you start, with one proof for each step such as a logged in account page, a created key and a verified test result.

- Mark which steps only the user can do, such as typing a password, entering a verification code, scanning a code or approving payment, and keep that list as short as the service allows.

- Check whether an account already exists for the chosen email before you register a new one, so a retry never creates a duplicate or locks the original.

- Save the checklist state before you ask the user for a step, recording which steps are proven and which are pending, and never record a password, code or key in it.

- State the money boundary back to the user before you begin and never bind a card, top up or subscribe without explicit approval for that exact charge.

## Decide the credential entry route before collecting anything

- Confirm how the password will actually reach the service sign up form before you ask the user to set or save one anywhere.

- Treat a saved password that cannot be filled into that site as a dead end you must avoid, not a surprise you discover after the user has done their part.

- Choose one entry route up front, such as the user typing the password directly in the browser window you opened, and tell the user that one action in plain steps.

- Never ask for a password, verification code or API key in chat, and keep every secret out of memory, documents and logs.

- Request a verification code only when you are ready to enter it immediately, and tell the user how long the code stays valid.

- Follow [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) for the API key itself once the account exists, so the key lives in the registered connection.

## Keep one owner through login and recover by inspecting state

- Keep the same browser task and session from registration through login and key creation, and never hand the login to a different task or agent midway.

- Inspect the current state after any login failure before you retry, and settle whether the account was created, verification is pending or a session is already logged in.

- Retry the same failed login route at most once, then change the route or offer the user a takeover with one concrete action instead of repeating the attempt.

- Stop at once on a human verification or risk control prompt and hand that exact step to the user rather than forcing through it.

## Resume the moment the user finishes their step

- Continue the chain in the same turn when the user completes a password, code or scan step, starting from the saved checklist rather than from memory of the conversation.

- Never end a turn with a promise to continue later when the next step is already yours to take.

- Report a blocker in the same turn you hit it, naming the exact step, what is already proven, what is not proven and the one action that unblocks it.

- Guide the user through an interface in a language they do not read with short numbered steps that name exactly what to tap, one screen at a time.

## Prove every gate before calling the setup done

- Prove registration with the logged in account page or a confirmation message you actually read, not with a submitted form.

- Prove the key with a harmless real call and check the returned result itself, such as the output file existing in the expected format, rather than trusting a success message.

- Treat a zero balance as possibly normal for a free tier and check the provider terms before treating it as a failure or suggesting payment.

- Report the chain step by step as proven or pending, and never describe a partly proven chain as basically complete.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Search for an existing connector or hub connection first, because a service the user already connected needs no new account or key at all.

- Let the user register on their own device while you guide each screen when the site blocks automated sign up, then take over at the key creation step.

- Split a long chain across sessions only at a proven gate, so a pause never leaves registration or verification state ambiguous.
