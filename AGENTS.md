# AGENTS.md

Instructions for coding agents working in this repository.

## Start here

This repo is a **skills pack**: small Markdown workflows that an agent loads when a
task fits. Before you write code, do this:

1. List `skills/`.
2. Match the task to one skill's `when-to-use` line.
3. Read that `SKILL.md` and follow its steps in order.
4. If two skills fit, run them in this order: `spec-writing` → `task-management` →
   `test-driven-development` → `code-refactoring` → `security-review` →
   `documentation` → `release-review`. `debugging` can start at any point.

Do not load every skill. Load the one or two the task needs.

## Working rules

- **Read before writing.** Open the files you are about to change and the tests that
  cover them. Never edit a file you have not read in this session.
- **Small steps.** One concern per change. If a change needs a new file, say why in the
  commit message.
- **Prove it runs.** Run the project's tests and the command from the README before
  you report done. A change you did not run is a guess.
- **No silent scope changes.** If the task needs something outside its scope, stop and
  report it instead of adding it.
- **No secrets in the repo.** No tokens, keys, passwords or personal data in code,
  tests, fixtures or commit messages.
- **Ask when the goal is ambiguous.** One short question beats a wrong implementation.

## Definition of done

- [ ] The change matches the request and nothing more.
- [ ] Tests exist for new behaviour and pass.
- [ ] Existing tests still pass.
- [ ] README or docs updated if behaviour or usage changed.
- [ ] No debug prints, commented-out code or TODOs left behind.
- [ ] The final report says what changed, what you ran, and what is still open.

## Repository conventions

- Language: Markdown for skills, Python 3 stdlib only for `tools/`.
- Skill folders: `skills/<kebab-case-name>/SKILL.md`.
- Every `SKILL.md` starts with frontmatter: `name`, `description`, `when-to-use`.
- Keep each skill under about 150 lines.
- Run `python3 tools/validate.py` after adding or editing a skill.
