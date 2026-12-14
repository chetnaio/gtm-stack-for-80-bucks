# Skill format

```
skills/<name>/
  SKILL.md          frontmatter + instructions
  references/       optional: long material, dated facts
```

Frontmatter:

```yaml
---
name: <folder name>
description: <what it does + "Use when …" with the words people actually say>
when_to_use: <comma-separated trigger phrases>
argument-hint: "[what to pass]"
version: 0.1.0
---
```

Every skill: loads `marketing-ground-rules` first, has numbered phases, writes its output to a named file
under `./campaigns/` or `./brand/`, ends with a one-line read plus one recommended move, and keeps a changelog.
