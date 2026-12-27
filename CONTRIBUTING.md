# How changes get made here

1. Start from an issue. If there isn't one, open one that says what is wrong or missing and how you will know it is done.
2. Branch from an up-to-date `main`. Name the branch `<type>/<issue number>-<short-name>`, such as `fix/2-week-total`.
3. Make one change per branch. If you spot something else, open an issue for it.
4. Add or update tests. A bug fix starts with a test that fails because of the bug.
5. Run `uv run python scripts/check.py` until it passes.
6. Open a pull request that links the issue with `Closes #<number>`.
7. Read your own diff on GitHub before anyone else does.
8. Squash and merge once CI passes, then delete the branch.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/): `<type>: <what changes>`.

| Type | Use it for |
| --- | --- |
| `feat` | New behavior for users |
| `fix` | A bug fix |
| `docs` | Documentation only |
| `test` | Tests only |
| `refactor` | Restructuring with no change in behavior |
| `chore` | Maintenance, such as a version bump |

Example: `fix: count exactly 7 days in week total`
