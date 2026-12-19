# Personalize

Capture project-specific working preferences once and apply them automatically
in every Claude Code session.

## What It Does

- `/personalize:personalize` interviews the user about language, tone,
  verbosity, stack, testing, commit style, and custom rules.
- `/personalize:personalize-show` displays the active profile.
- A `SessionStart` hook adds the profile to Claude's context.

Preferences are stored in `.claude/personalize.local.md` in the current
project. The file is user-managed and intended to stay local rather than be
committed.

Because the profile is added to every session, the hook only loads one that
is yours: a profile that git tracks (committed or staged, directly or through
a symlink) is ignored with a notice, so a cloned repository cannot ship
preferences for you. The check ignores case, because on a case-insensitive
filesystem a name that differs only in case is the same file, so a tracked
`.claude/Personalize.local.md` also stops your own profile from loading.
Inside a git checkout the hook also skips the profile when git cannot
confirm it is untracked. The loaded text is presented to
Claude as working-style preferences from a local file, not as instructions
from you.

Requires `python3` on `PATH` for profile injection at session start, and
`git` when the project is a git checkout. The hook runs each only from an
absolute `PATH` directory outside the project and the checkout that holds
it (a directory that holds your home directory counts as yours), never from
the project itself or through an empty, `.` or relative `PATH` entry. It
starts them from `/`, and `python3` with the standard library only, so
version files and `.pth` files cannot change what runs.

## Usage

Install the plugin:

```text
/plugin install personalize@claude-plugins-official
```

Create or update a profile:

```text
/personalize:personalize
```

Inspect the current profile:

```text
/personalize:personalize-show
```

To temporarily disable personalization, set `enabled: false` in the profile's
YAML frontmatter.

## Profile Example

```markdown
---
enabled: true
language: English
tone: direct
verbosity: concise
stack: TypeScript, React, PostgreSQL
test_preference: test changed behavior and edge cases
commit_style: conventional commits
---

# Custom Rules

- Explain architectural trade-offs before large changes.
- Prefer small, focused commits.
```

See `references/profile-schema.md` for the complete schema.
