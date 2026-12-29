---
name: spec-writing
description: Turn a vague request into a short, testable spec before writing code.
when-to-use: The request is one or two sentences, the acceptance criteria are unclear, or two people could build two different things from it.
---

# Spec writing

Write the spec the code will be judged against. Ten minutes here saves a rewrite.

## Steps

1. **Restate the request in one sentence.** "When <situation>, the system should
   <behaviour>, so that <who> can <outcome>." If you cannot fill every slot, you have
   found the gap; ask one question about the missing slot.
2. **List the non-goals.** Two or three things this change deliberately will not do.
   Non-goals stop scope creep better than any other section.
3. **Write acceptance criteria as checks.** Each line must be falsifiable: a person
   can run it and answer yes or no. "Search is fast" is not a criterion; "a search over
   10,000 rows returns in under 300 ms on the reference machine" is.
4. **Name the constraints.** Language and version, existing APIs that must not change,
   performance ceiling, deadline, anything already decided.
5. **List open questions with a default.** For each one write the answer you will
   assume if nobody replies, so work can continue.
6. **Sketch the plan.** Files to add or change, in order, with the test that proves each
   step. Keep it to a handful of bullets.
7. **Get one confirmation.** Post the spec (goal, non-goals, criteria, plan) and wait
   for a yes before writing code. If nobody is available, proceed on the stated
   defaults and say so in the final report.

## Checklist

- [ ] Goal is one sentence and names the user or caller who benefits.
- [ ] At least two non-goals are written down.
- [ ] Every acceptance criterion can be marked pass or fail by someone else.
- [ ] Constraints include anything that would make a solution unacceptable.
- [ ] Open questions have defaults, not just question marks.
- [ ] The plan names the first file you will touch.

## Anti-patterns

- A spec that restates the ticket without adding decisions.
- Acceptance criteria phrased as adjectives ("clean", "robust", "user-friendly").
- Designing the solution in the spec before the behaviour is agreed.
- Asking five questions at once; ask the one whose answer changes the design.
