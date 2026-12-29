---
name: release-review
description: Run the pre-release checks that stop a version from shipping broken.
when-to-use: You are tagging a version, merging a large branch, deploying, or handing a build to someone else.
---

# Release review

A release is a promise. Check the promise before you make it.

## Steps

1. **Freeze the scope.** List what is in this release and what is not. Anything merged
   after the freeze needs a reason written down.
2. **Confirm the version and changelog.** Version number matches the change (patch for
   fixes, minor for features, major for breaking). Changelog entries are written for
   users, in their words, with the issue or PR reference.
3. **Run the full checks from a clean state.** Fresh clone or clean build directory,
   dependencies installed as a user would, full test suite, linter, type check, build.
   Record the commands and the result.
4. **Test the artifact, not the source.** Install or run what you will actually ship and
   exercise the main flow by hand once.
5. **Check the migration path.** Database or config changes: forward migration runs on a
   copy of real-shaped data, and there is a rollback that has been tried at least once.
6. **Check the risky edges.** Empty state, large input, permissions denied, network
   failure, old client version, feature flag off.
7. **Write the release note for the person on call.** What changed, what to watch, how to
   roll back, who to ask.
8. **Tag, publish, verify.** After publishing, confirm the artifact exists, the version
   is what you meant, and the install command works from scratch.
9. **Watch for thirty minutes.** Errors, latency, logs. Then say whether the release
   stands or rolls back.

## Checklist

- [ ] Scope frozen and written down.
- [ ] Version and changelog agree with the change.
- [ ] Full suite green from a clean checkout.
- [ ] The shipped artifact was installed and used once.
- [ ] Rollback exists and was tested.
- [ ] On-call notes written before publishing.

## Anti-patterns

- Shipping on a Friday afternoon with no rollback path.
- "Tests pass" when only the ones you touched were run.
- A changelog that lists commits instead of user-visible changes.
- Tagging before the artifact is verified.
