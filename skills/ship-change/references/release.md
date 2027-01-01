# Release

Read this at step 7.

## Before you ask

- Find out what else goes out with it: compare the last release with the branch.
- Check the permission and the config of each target now, not during the release.
- Decide: roll back, or fix forward? Code can go back, changed data often cannot. For a data change, prove that a restore works, not only that a backup exists.
- A schema change must work with the old and the new code at the same time.
- Know what happens to old records, old links, and old clients.

## Ask

One message: what goes out and to whom, the rules that are not checked, how to roll back, and the choices that the user did not approve yet. A merge that deploys and a release to customers are 2 steps: name both. A yes to one is not a yes to the other.

## After the yes

1. Release to the smallest group first, and check it there before the next one.
2. A green deploy is not a working system. Look for the new version, and try the main path. Do not make a real order, payment, or message as a test without a yes.
3. It is worse than before: roll back first, then look for the cause.
4. Report what you checked on the live system, and what you did not.
