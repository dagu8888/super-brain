# Avatar Profile Images

## Screen the reference before you generate

- Look at the reference image the user supplied before you call `avatar.create`.

- Identify the art style, the character traits, the gaze, the pose, the clothing and the exposure level in that reference.

- Explain before you generate when the reference shows near nude or sheer wet clothing that this level of exposure will not generate.

- Name the traits you will keep, such as the art style, the character, the gaze and the pose, so the user can see what will carry over.

- Use [Avatar Dance Videos](/opt/muse/skills/avatar-dance-videos/SKILL.md) when the user asks for dancing videos instead of a still profile image.

## Offer a version that can be made

- Describe a revised version that keeps the art style, the character, the gaze and the pose while changing the clothing to fully covered styling that can generate.

- Ask the user to confirm the revised version or to supply a different reference.

- Wait for that confirmation before you call `avatar.create`.

- Do not promise a result at the blocked level of exposure while you wait for a reply.

## Generate options and apply the chosen one

- Call `avatar.create` once you have a confirmed reference or a confirmed description.

- Generate several options from the same confirmed description so the character stays consistent across them.

- Show the options to the user and ask the user to pick one.

- Apply only the option the user picks.

- Tell the user in plain terms when generation fails and offer a revised version instead of repeating the same blocked request.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a second reference when the first reference is unclear about the character or the art style.

- Offer a small set of style choices when the user describes the avatar only in words.
