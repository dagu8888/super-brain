# Named Tool Referent Check

## Split the name into candidates before acting

- Treat a bare name with no link, a name tied to words like latest, new, replica or open version, and a name that also belongs to an older established project as ambiguous until searched evidence settles it.

- Search the web and GitHub yourself for every plausible referent, including the established project, any just released feature or model of that name, and community replicas named after it.

- Check the dates on what you find, because a project whose last release is years old is unlikely to be the latest technology the user means, and a repository created days ago is a replica or a namesake rather than the established tool.

- Use the surrounding clues the user already gave, such as the platform they run, the capability they described, or a vendor they named, to rank the candidates before you ask anything.

- Never ask the user to supply the link or project name as your first move, since hunting candidates is your job and the user named the thing because they expect you to find it.

## Confirm the referent before installing anything

- Present the candidates you found distinguished by what each one does, who made it, when it appeared and which platforms it supports, and name the one the evidence points to.

- Confirm the choice with the user before installing, deploying or running anything when more than one candidate stays plausible, or when the tool would control their computer, read their screen or microphone, hold credentials or cost money.

- Proceed without a confirmation round only when one candidate matches every clue and the action is cheap to undo, and still state which referent you took it to be in the same message.

- Keep a vague bundle of newest features split the same way, naming each model or feature it could mean instead of diving into the first one that matches a keyword.

## Vet the chosen candidate on the machine it will run on

- Verify platform support from the repository itself, including whether the user's operating system is a supported release or only a preview, and exclude a popular candidate that does not really run there.

- Check what the tool needs before recommending it, covering model access, API keys, subscriptions, local model downloads, and the permissions it asks for.

- Prefer a candidate with a signed or checksummed release, recent maintenance and a clear license, and say plainly when a fast moving replica has none of those yet.

- Name the machine the tool must live on, since a tool that controls a desktop does nothing installed in a sandbox, and ask which of the user's machines only after the shortlist is ready.

- Guide the install in the user's language one step at a time once they pick, naming exactly what to tap or run, instead of handing over the raw readme.

## Recover cleanly when the wrong referent shipped

- Stop the wrongly installed tool, confirm it is no longer running, and say so in the same turn you own the miss.

- Deliver the searched shortlist yourself in that recovery, with the excluded candidates and the reason for each exclusion, rather than leaving the user to find links.

- Leave the final machine and candidate choice to the user as one small decision with the preparation already done.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use [GitHub](https://github.com/) to search repositories by the bare name and by replica style variants, and verify creation date, latest release, platform builds and permissions on each repository page before ranking it.

## Alternatives for better results

- Ask what the user wants the tool to do for them when two candidates still fit after searching, since the intended job usually separates them faster than the name does.

- Offer the fully local or zero cost candidate alongside the popular one when both fit, naming the extra setup it trades for the saving.
