# CLAUDE.md

Project instructions for Claude Code.

## What this project is

`agent-skills-pack` is a collection of Markdown skills for coding agents. Each skill is
`skills/<name>/SKILL.md` with YAML frontmatter (`name`, `description`, `when-to-use`)
and a body of steps.

## How to work here

1. Before starting a task, check `skills/` and open the skill whose `when-to-use`
   matches. Read it fully, then follow its steps.
2. Skill priority when several fit: `spec-writing` → `task-management` →
   `test-driven-development` → `code-refactoring` → `security-review` →
   `documentation` → `release-review`.
3. Treat `AGENTS.md` as the shared working rules for this repo. They apply even when no
   skill is loaded.

## Editing skills

- Keep the three frontmatter keys. `when-to-use` must be a trigger sentence an agent can
  match, not a topic list.
- Steps are imperative and ordered. Each step names how you know it worked.
- Prefer a checklist and an anti-patterns section over prose.
- After editing, run:

```bash
python3 tools/validate.py
```

It checks frontmatter, folder/name agreement, duplicate names and line counts.

## Style

- English, plain words, short sentences.
- No emoji, no marketing language.
- Code blocks must be copy-pasteable.

## Don't

- Don't add a skill that duplicates an existing one; extend the existing file.
- Don't add dependencies. Everything here is Markdown plus stdlib Python.
- Don't reformat unrelated files in the same change.
