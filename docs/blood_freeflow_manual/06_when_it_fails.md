# When it fails

**Look for what you see in the left column.**

## At the start

| What you see | What to do |
|---|---|
| "One thing is missing", or "Two things are missing" | press **Install**. It installs only what is named there, and only for you |
| "One thing is too old" | press **Update**. Your key and your Heroes stay |
| "That could not be installed" | open **What it said** to see why. Look whether you are on the internet, and press **Try again** |
| "Hero does not start on this computer" | press **Try again**. **What it said** tells more |
| "That is not your password" | type it again. Nobody can reset it. With your 12 words you can bring your key to another computer |
| "These 12 words are no key" | look at each word, and at their order |
| "This key is on this computer already" | go back, and sign in with its password |
| There is no key file in the list | put it in your downloads. It then shows by itself |

## With your Heroes

| What you see | What to do |
|---|---|
| "Freeflow is not on this Hero yet" | press **Install**. When there is no such button, ask an admin of that Hero |
| "Freeflow on this Hero is too old for this window" | ask who looks after the Hero to update it. On your own, get the newest source and type `make run` |
| "No answer" | the Hero is off, or you are not on the internet. Press **Try again** |
| "Hero on this computer does not answer" | go back to your Heroes. There it is started again |
| "You have no access to this Hero" | ask its owner. For now Freeflow is only for the admins of a Hero |
| "This Hero does not take the secret" | the link was used already, or is too old. Ask for a new one |
| "Heroes that you added elsewhere are not here now" | the ledger cannot be reached. The Heroes of this computer work as always |

## In a space

| What you see | What to do |
|---|---|
| "This space works with nothing yet" | press **Edit the space**, and choose services |
| A component that you look for is not in **Add** | its service is not in this space, or does not run. Press **Edit** on the space |
| One component says that something is wrong | its service stopped. The others go on. Start that service again |
| "Trying again…" at the top | the Hero is away for a moment. Wait, or press **Try now** |
| "This session stopped" | press **One step back**, or **New session**. All steps are kept |
| "You have no access to this session" | it is the session of somebody else. Nobody can share one yet |
| "This link is not complete" | copy the whole link again |
| "Cannot copy: this computer has no clipboard program" | on Linux, install `wl-clipboard` |

When the service on a Hero does not do what you expect, type there:

```bash
hfreeflow --status
hfreeflow --logs -n 100
```
