# Task handoff template

Status: untested. Copy one per task, for example to `tasks/<short-name>.md`. Delete lines that do not apply. If you cannot fill in "Player outcome" and "Acceptance checks", the task is not ready to delegate.

```markdown
# Task: <verb and object, e.g. "Add daily reward claim">

Status: ready | building | needs review | needs human playtest | done | dropped
Phase: prototype | vertical slice | production | launch | live
Base commit: <hash the worker must start from>

## Player outcome
What the player can do or feels after this, in one or two sentences.

## Context to read first
- <design doc section, module, or knowledge base file>

## Scope
In:
Out:

## Files
Owned by this task (may edit):
Read only:
Shared, ask first (project file, remotes, player data, CLAUDE.md):
Studio instance: <studio_id and dev place, or "none">

## Interfaces
Existing functions, remotes and data shapes to use, with exact names and types.
New ones this task introduces.

## Acceptance checks
Each one must be observable. Include one failure case.
- [ ] <action> -> <visible or logged result> (checked by: test | playtester | human)
- [ ] <bad or repeated input> -> <safe result> (checked by: ...)

## Decisions already made
Choice and reason, so nobody reopens it by accident.

## Stop and ask when
- the task needs a file outside the owned list
- the same check has failed three times
- it would change saved player data, prices, or anything already live
- turns or spend reach <limit>

## Worker report (filled in on return)
Commit / branch:
Files changed:
Checks, each with evidence, or NOT TESTED:
Assumptions made:
Changes needed in shared files:
Left for the human to judge:
```
