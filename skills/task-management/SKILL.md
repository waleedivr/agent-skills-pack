---
name: task-management
description: Break a large job into ordered tasks, track them, and hand off cleanly.
when-to-use: The work will take more than one sitting, has several independent parts, depends on someone else, or you are handing work to another person or agent.
---

# Task management

A task is a unit of work with a clear finish line. If you cannot tell whether it is
done, it is not a task yet.

## Steps

1. **Write the outcome.** One sentence: what will be true when the whole job is done.
2. **List the tasks.** Each starts with a verb and names its finish line: "Add
   pagination to `/orders` and a test for the last page". Ten tasks is a warning sign;
   group them under a milestone instead.
3. **Order by dependency, not by preference.** Mark what blocks what. Start with the
   task that unblocks the most others, and with the riskiest unknown early, because it
   may change the plan.
4. **Size each task.** If one is longer than a day, split it. If one is under ten
   minutes, merge it into its neighbour.
5. **Add a first action per task.** The next physical step: "open `pricing.py` and read
   `total()`". This removes the stall between deciding and starting.
6. **Keep one status list.** Open, in progress, blocked, done. Update it when the state
   changes, not at the end of the day.
7. **Record blockers with what you need and from whom**, and the date you asked.
8. **Write the handoff at the end of every session.** What is done, what is next, where
   the work lives, what you tried that failed. Assume the next reader has no memory of
   this session.

## Checklist

- [ ] Every task has a verifiable finish line.
- [ ] Dependencies are explicit.
- [ ] The riskiest unknown has an early task.
- [ ] Blocked items say what would unblock them.
- [ ] The handoff names the exact next action and its file or link.

## Anti-patterns

- A task list that is really a wish list: "improve performance", "clean up".
- Tracking in your head or in a chat message that will scroll away.
- Starting the fifth task because the first one got hard.
- A handoff that says "continue with the work" and nothing else.
