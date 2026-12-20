# Working agreements

- Keep this an experiment in BDD, not a new CAD library.
- Use the same feature files in Behave and pytest-bdd.
- Keep command generation and real native geometry inspection separate.
- Never simulate geometry in the native suite or derive expected values from the implementation under test.
- Use standard runner options, a single simple CI workflow, standard Python AST/literal parsing for expected calls, and no custom grammar or test runner.
- Keep specifications compact and assert only relevant properties. Use independent engineering formulas instead of manually calculated decimal constants when volume matters.
- Document any shorthand or limits.
- Record actual evidence separately; never claim an unexecuted test passed.
- Write documentation and code in plain technical English.
