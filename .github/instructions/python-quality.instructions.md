---
description: "Use when editing Python files in this repo to keep code professional, readable, and easy to verify."
applyTo: "**/*.py"
---
Follow these repo standards when editing Python files:

- Prefer small, maintainable changes over broad rewrites.
- Keep functions focused and name variables clearly.
- Add or keep docstrings for public functions and classes.
- Preserve cross-platform paths using `pathlib.Path`.
- Verify behavior with a real command or test before claiming success.
- When changing setup or execution flow, update `README.md` or examples if needed.
- Avoid hardcoding secrets, tenant IDs, client IDs, or subscription values.
