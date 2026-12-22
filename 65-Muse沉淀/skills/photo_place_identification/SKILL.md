# Photo Place Identification

## Set the precision the task is allowed before digging

- Establish whose photo it is and what the answer is for, since identifying a public landmark or a place in the user's own material is ordinary help, while pinpointing where another person currently is needs a clear and legitimate context first.

- Keep clues about another person at general area level, such as the city or commercial district, and do not supply precise coordinates, an exact address or directions to go to them.

- Ask about the purpose when it is unclear and the request is for exactness about someone else, and continue the general area identification while that question stands.

## Build the evidence chain clue by clue

- Read the photo metadata first and report what it does and does not hold, separating a capture time or device from any location it may not contain.

- Enlarge the decisive details before naming them, covering storefront signs, branch suffixes, mascots and reflections, and mark each reading as clearly read, partly read or guessed.

- Verify a brand from its actual marks before using it as a landmark, since similar mascots and sign colours across chains are an easy misread that then anchors the whole chain.

- Treat a same name mall, street or branch suffix as a candidate generator rather than proof, and check every same name candidate the clue produces.

- Require independent support for the combination, ideally the neighbouring shops in the same left to right order, and list which neighbours stayed unverified instead of letting one confirmed shop carry the conclusion.

- State a confidence that matches the verified share of the chain, and keep it from rising just because a later clue agrees with the city while the exact spot stays unproven.

## Present coordinates only at the precision earned

- Give coordinates only for a verified public place in the user's own material or a public landmark task, naming the coordinate system they use and converting deliberately when the user's map service uses a different one. A public place name does not lift the general area limit when the coordinates would pinpoint another person.

- Say what point the coordinates actually mark, such as the mall or intersection, and give the honest radius around it instead of presenting a converted nearby point as the exact shooting spot.

- Correct a misread openly in the turn a better clue overturns it, restating which parts of the chain survive and which depended on the wrong reading.

- Offer the one check that would settle it, such as an unredacted original or a street view comparison of the neighbouring signs, when the evidence cannot close the case.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for the original file rather than a screenshot when signs are too small to read, since the extra resolution often settles the brand and branch clues at once.

- Compare candidates in parallel when several same name places fit, so the weakest candidate is excluded by evidence rather than by search order.
