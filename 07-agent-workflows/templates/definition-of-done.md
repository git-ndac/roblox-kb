# Definition of done

Status: untested. Trim it to your project. Items marked **[script]** should be a command or hook that returns pass or fail, not something an agent claims.

## Every change
- [ ] Each acceptance check in the handoff has evidence. Anything without evidence is listed as not tested.
- [ ] **[script]** Format, lint, type check and unit tests pass on the merged commit, not only on the branch.
- [ ] **[script]** Only the owned files changed.
- [ ] No new errors or warnings in the Studio console during a play session.
- [ ] Tunable numbers live in config.
- [ ] You have read the diff, or at least its summary and every shared-file change.
- [ ] Committed, so it can be reverted alone.

## If players can see it
- [ ] You played it yourself for at least one full loop.
- [ ] Checked at a phone screen size, and on a real phone before release.
- [ ] You can say in one sentence why it makes the game better. If not, cut it.

## If it touches remotes, saving, purchases or trading
- [ ] Reviewed by the read-only reviewer in a fresh context. Blockers fixed and checked again.
- [ ] The server validates every client value.
- [ ] Tested: spammed input, leaving mid-action, rejoining, failed load, repeated receipt.
- [ ] Tested with two or more clients if players interact.
- [ ] Old saved data still loads.
- [ ] Tested against development data, never production player data.

## Before publishing (a person does this)
- [ ] The place version to roll back to is written down.
- [ ] A person outside the project has played this build without help.
- [ ] Prices, odds, text and assets checked against current Roblox policy.
- [ ] The metric that should move, and the result that would make you revert, are written down.
- [ ] A person pressed Publish.
