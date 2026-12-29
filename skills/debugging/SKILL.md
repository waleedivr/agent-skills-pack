---
name: debugging
description: Find the real cause of a failure before changing code.
when-to-use: A test fails, a bug is reported, output does not match the spec, or something works locally and fails elsewhere.
---

# Debugging

The goal is the cause, not a change that makes the symptom disappear.

## Steps

1. **Write the symptom as a fact.** Command, input, expected output, actual output,
   error text, environment. "It does not work" is not a symptom.
2. **Reproduce it.** Run the smallest command that shows the failure. If you cannot
   reproduce it, gather the environment details (version, OS, data, config) before
   changing anything.
3. **Find the last known good point.** Which version, input or step worked? A
   bisect over commits, inputs or config values turns a mystery into a range.
4. **Read the error and the code it names.** Read the whole stack trace, then open the
   file and line. Half of all debugging ends here.
5. **Form one hypothesis and test it.** "The cache key ignores locale, so the second
   request serves the wrong page." Predict what you will see if it is true, then check
   that specific thing.
6. **Instrument, do not guess.** Add one log or assertion at the boundary where reality
   diverges from expectation. Remove it afterwards.
7. **Fix the cause.** Add a regression test that fails before the fix and passes after.
8. **Look for the same bug elsewhere.** Copy-paste means the same mistake usually exists
   in more than one place.

## Checklist

- [ ] You can reproduce the failure on demand.
- [ ] You can state the cause in one sentence.
- [ ] A regression test fails without the fix and passes with it.
- [ ] Temporary logging and debug flags are removed.
- [ ] The report says what the cause was, not only what you changed.

## Anti-patterns

- Changing several things at once and calling it fixed when the symptom stops.
- Adding a `try/except` that hides the error.
- Blaming the framework before reading your own code.
- "Fixed" with no test and no explanation of the cause.
