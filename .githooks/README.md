# Optional local commit gate

Run from the root of a local clone:

```sh
git config --local core.hooksPath .githooks
```

The pre-commit hook validates a temporary copy of the exact staged Git tree,
leaves your working files untouched, and rejects commits that fail the shared
offline checks. Set PYTHON to your Python executable if needed. Requires Git,
a POSIX shell, tar and Python 3.10 or later (CI uses 3.13).

Hooks are opt-in and do not run for GitHub API commits. Check the existing
hooksPath before replacing it; integrate with any other hooks you rely on.
For agents and API-based changes, run the same gate on the exact proposed
tree before publishing. CI also runs the gate on pushes and pull requests.

The gate checks structure and consistency, not mathematical correctness.
Problem-specific verification is still required. A failed gate must be
addressed, not bypassed.

[Repository guidelines](../AGENTS.md) · [Contributor guide](../CONTRIBUTING.md)
