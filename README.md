# agent-skills-pack

Eight ready-to-use **skills** for coding agents, written as plain Markdown.

A skill is a small folder with a `SKILL.md` file: YAML frontmatter that tells the agent
*what the skill is* and *when to use it*, followed by the steps to follow. No framework,
no SDK, no build step. Any agent that can read files can use them, and you can edit
them in a text editor.

This is the 2026 way of teaching an agent a workflow. Instead of stuffing every rule
into one giant system prompt, you keep each workflow in its own file and let the agent
load the one that fits the task.

## What is inside

| Skill | Use it when |
| --- | --- |
| [`spec-writing`](skills/spec-writing/SKILL.md) | A request is vague and you need to agree on what "done" means before writing code |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | You are adding behaviour and want tests to drive the design |
| [`code-refactoring`](skills/code-refactoring/SKILL.md) | You need to change structure without changing behaviour |
| [`debugging`](skills/debugging/SKILL.md) | Something is broken and the cause is not obvious |
| [`security-review`](skills/security-review/SKILL.md) | You are about to ship code that touches input, auth, secrets or dependencies |
| [`documentation`](skills/documentation/SKILL.md) | You need a README, API docs or examples another person can follow |
| [`task-management`](skills/task-management/SKILL.md) | A job is too big for one pass and needs to be broken down and tracked |
| [`release-review`](skills/release-review/SKILL.md) | You are cutting a version, merging a big branch or deploying |

Each skill is a folder under `skills/`:

```
skills/
└── test-driven-development/
    └── SKILL.md
```

## Install

### Claude Code

Project level (recommended, so the team shares the same skills):

```bash
mkdir -p .claude/skills
cp -r skills/* .claude/skills/
```

User level (available in every project):

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

Claude Code lists the available skills in its context and opens the matching
`SKILL.md` when a task fits. `CLAUDE.md` in this repo is a ready-made project
instruction file you can copy next to it.

### Codex

Codex reads `AGENTS.md` from the repository root. Copy `AGENTS.md` into your project
root and keep the `skills/` folder next to it. The file tells the agent where the
skills live and which one to open for which kind of task.

```bash
cp AGENTS.md /path/to/your-project/AGENTS.md
cp -r skills /path/to/your-project/skills
```

### Cursor

Cursor also reads `AGENTS.md` at the repo root, so the same two files work. If you
prefer Cursor rules, copy a skill body into `.cursor/rules/<name>.mdc` and keep the
frontmatter as a comment header.

```bash
mkdir -p .cursor/rules
cp AGENTS.md .
cp -r skills .
```

### Anything else

Any agent that can list and read files works. Point it at the folder:

> Read `skills/` before starting. Pick the skill whose `when-to-use` matches this task
> and follow its steps.

## Anatomy of a skill

```markdown
---
name: debugging
description: Find the cause of a bug before changing code.
when-to-use: A test fails, a bug is reported, or behaviour does not match the spec.
---

# Debugging

## Steps
1. ...
```

- `name` - short, kebab-case, matches the folder name.
- `description` - one sentence on what the skill does.
- `when-to-use` - the trigger. This is the line the agent matches against the task.
- The body - numbered steps, a checklist, and the mistakes to avoid.

Keep a skill under roughly 150 lines. A skill that is too long gets skimmed, and a
skill that repeats the obvious wastes context.

## Using a skill in a prompt

```
Use the test-driven-development skill for this change.
```

or, if your agent picks skills on its own, just describe the task and it will open
the matching file.

## Add your own

1. `mkdir -p skills/my-skill` and write `skills/my-skill/SKILL.md`.
2. Fill in the three frontmatter fields. Make `when-to-use` specific: "when the user
   asks for a database migration" beats "when working with databases".
3. Write steps an agent can actually follow, in order, with the checks that prove each
   step worked.
4. Run `python3 tools/validate.py` to check every skill has valid frontmatter.

## License

MIT - see [LICENSE](LICENSE).
