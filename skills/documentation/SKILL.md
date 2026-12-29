---
name: documentation
description: Write a README, API doc or example that a stranger can follow to a working result.
when-to-use: You shipped something someone else will run, the usage is not obvious from the code, or the existing docs no longer match behaviour.
---

# Documentation

Document what the reader needs to succeed, in the order they need it.

## Steps

1. **Name the reader and the job.** "A developer who has the repo cloned and wants a
   working local run in five minutes." Write for that person, not for the author.
2. **Start with what it is and why.** Two or three sentences. What problem it solves and
   what it does not do.
3. **Then the fastest path to a working result.** Install, one command, the output they
   should see. Copy-pasteable, with real values.
4. **Then the reference.** Options, environment variables, file layout, endpoints. A
   table beats prose.
5. **Then one worked example per common task.** Real commands, real output, including
   the boring ones (reset, clean, debug).
6. **Then troubleshooting** for the three failures people actually hit, with the exact
   error text and the fix.
7. **Test every command you wrote.** Run it in a clean shell. If you did not run it,
   mark it or drop it.
8. **Date the version.** Say which version the docs describe, and where the changelog is.

## Checklist

- [ ] First screen says what it is, who it is for, and the one command to start.
- [ ] Every code block was run as written.
- [ ] No placeholder values left (`YOUR_KEY`, `example.com` where a real one is needed).
- [ ] Prerequisites and versions stated.
- [ ] Limits and known issues stated plainly.
- [ ] Links resolve.

## Anti-patterns

- Documentation that lists features instead of tasks.
- A quickstart that skips a step the author had already done.
- Screenshots of text that will change; use text.
- "Coming soon" sections that stay for a year.
