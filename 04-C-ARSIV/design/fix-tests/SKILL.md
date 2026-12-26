---
name: fix-tests
description: Run the test suite, find failures and fix them one at a time until green.
---

Fix the failing tests.

1. Run the project test command (check CLAUDE.md or package.json / pyproject.toml).
2. Pick the first failure. Read the test and the code it exercises.
3. Fix the cause, not the test. Never delete or skip a failing test to make the suite pass.
4. Re-run that single test, then the full suite.
5. Repeat until green. Report the final command output.

If a test fails for an environment reason (missing service, network), say so and stop.