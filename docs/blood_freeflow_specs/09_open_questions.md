# Open Questions

1. **A contract of its own?** This book gives Blood Freeflow its own methods, made as the steps need them. The other way is to keep those of `hero_freeflow`. Its components are web pages, which a native window does not draw, so its spaces could not be shown either way.
2. **Which comes second?** Back, forward and links come before talking here. Talking first is possible: the steps are kept from the beginning in both cases.
3. **The size of a component.** A happ does not say how large it wants to be. The layout can measure what it shows. Or a happ names its size in `happ.otoml`.
4. **Small components.** The happs that services carry are mostly whole applications. Do services get small ones as well, such as "the next three events", or are those made by the agent?
5. **Without a router.** A computer without hero_router cannot connect. Does the window need a way without one, as for a phone?
6. **Someone without access.** Here only who may read the space can be in a session of it. The other way: a member may add anybody, who then sees that session and nothing else of the space.
7. **What members see.** Here a component is read with the rights of who opened it, as on a shared screen. The other way: each member sees only what their own rights allow, and the same component can differ between them.
8. **Groups.** hero_communicator keeps groups with its contacts. Are those the groups of the access list, or does hero_router get groups for all services?
9. **Elements that are not built in.** A library is built into the window, so a new one needs a new window. Elements that load while it runs would need a safe way to run the drawing code of others. Is building in enough to begin with?
