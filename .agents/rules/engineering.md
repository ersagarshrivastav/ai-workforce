---
trigger: glob
globs: "**/*.py, **/*.toml, **/*.yml, **/*.yaml, **/*.json"
description: Engineering standards for Python services and configuration.
---
# Engineering standards
- Use type hints and Pydantic validation at trust boundaries.
- Keep provider integrations behind interfaces.
- Prefer small modules and explicit dependency injection.
- Add tests for new behaviour and policy transitions.
- Never log secrets, tokens, full personal records or sensitive payloads.
- Run formatting, linting and tests before reporting completion.
