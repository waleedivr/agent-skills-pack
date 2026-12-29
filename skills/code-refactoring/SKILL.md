---
name: code-refactoring
description: Change structure without changing behaviour, in small verified steps.
when-to-use: You need to clean up, rename, split or move code, remove duplication, or make a change safe to build on.
---

# Code refactoring

Refactoring means the observable behaviour stays exactly the same. If behaviour should
change, that is a separate change with its own tests.

## Steps

1. **Pin the current behaviour.** Find the tests that cover the code. If none do, write
   a few characterisation tests that record what it does today, including the odd
   behaviour you suspect is a bug. Mark suspected bugs; do not fix them in this pass.
2. **Run the suite and record the result.** You need a known-green baseline; otherwise
   you cannot tell your breakage from the existing breakage.
3. **Name the refactor in one line.** "Extract pricing rules from `checkout()` into
   `pricing.py`", "replace the flag arguments with an options object". One line, one
   change.
4. **Move in small steps.** Rename, run tests. Extract, run tests. Move, run tests. If a
   step touches more than about fifty lines, split it.
5. **Keep the public surface stable** unless changing it is the point. When it is, update
   callers in the same commit and say so.
6. **Delete dead code now.** Commented-out blocks, unused parameters, unreachable
   branches. Version control remembers; the reader does not need to.
7. **Report behaviour changes you found** rather than silently keeping or fixing them.

## Checklist

- [ ] Behaviour is covered by tests before you start.
- [ ] Each step leaves the suite green.
- [ ] No unrelated formatting or rename noise in the same change.
- [ ] No new public API without a caller.
- [ ] Suspected bugs listed in the report, not fixed silently.

## Anti-patterns

- A "refactor" commit that also changes behaviour, so reviewers cannot tell which is
  which.
- Rewriting a module from scratch because reading it is unpleasant.
- Introducing an abstraction for a single caller.
- Leaving both the old and new implementation behind "just in case".
