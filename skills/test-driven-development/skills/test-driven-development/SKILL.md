---
name: test-driven-development
description: Drive new behaviour with a failing test first, then the smallest code that passes.
when-to-use: You are adding or changing behaviour, fixing a bug that has no test, or the request is "make it work" with no test covering it.
---

# Test-driven development

Red, green, refactor. Each loop should be minutes long, not hours.

## Steps

1. **Write down the behaviour** in one sentence and the exact input and output you
   expect. If you cannot state the expected output, you are not ready to code.
2. **Write the smallest failing test.** Call the function or endpoint the way real code
   will. Use realistic values, not `foo` and `1`.
3. **Run it and read the failure.** A test that fails for the wrong reason (import
   error, typo) proves nothing. Confirm it fails because the behaviour is missing.
4. **Write the smallest change that makes it pass.** Hardcoding is allowed in this step
   if the next test will force the real logic. Do not add options nobody asked for.
5. **Run the test, then the whole suite.** Green means green everywhere, not just the
   new test.
6. **Refactor with the suite as a safety net.** Rename, extract, deduplicate. Run tests
   after every small move, not once at the end.
7. **Repeat for the next behaviour**, including the unhappy paths: empty input, wrong
   type, boundary value, permission denied, network failure.

## Test design rules

- One behaviour per test. The test name should read as a sentence:
  `test_rejects_expired_token_with_401`.
- Arrange, act, assert: three short blocks, no branching inside a test.
- Assert on observable output, not on internals you will want to change later.
- No sleeps. If you need to wait, inject a clock or poll with a deadline.
- A test that fails intermittently is a bug in the test or the code; fix it now.

## Checklist

- [ ] A new or changed behaviour has a test that fails without the change.
- [ ] Every new test failed at least once before you made it pass.
- [ ] The full suite passes locally.
- [ ] Boundary and failure cases are covered, not just the happy path.
- [ ] No test depends on another test's order or leftover state.

## Anti-patterns

- Writing code first and tests afterwards from the code's own logic.
- Asserting on log lines or private fields because the output is hard to reach.
- Mocking the thing under test, so the test proves the mock works.
- Deleting or loosening a failing test to get to green.
