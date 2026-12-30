# Open Questions

## For step 1

1. **Your Heroes on a new computer.** The router of each computer keeps its own list of Heroes. With only a master key, a new computer does not know them. The proposal: each Hero of a person keeps the list too, encrypted for that person. On a new computer they connect one of their Heroes, and the others are there.

## For step 3

2. **For whom a flow runs.** hero_reflex lets only the Hero itself and its admins start a flow, and a flow that the Hero starts has all rights of the Hero. For the asks of other members, a flow has to run for the person who asked, so that what they may not do fails there.
3. **What members see.** A component can be read with the rights of who opened it, as on a shared screen. Or each member sees only what their own rights allow, and the same component can differ between them.
4. **Someone without access.** Can a member add a person who may not read the space, only to this session?
5. **Groups of keys.** The groups in the specification of hero_auth have mail addresses as members. A Hero knows a person by their key. Its version in Blood has to take both.

## For later

6. **Element libraries from outside.** All libraries are built into the window. How can one be added without a new window? The drawing code of others has to run safely there.
