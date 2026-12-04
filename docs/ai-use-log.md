# AI use log

The brief allows AI tools but requires us to review and validate their output
and to acknowledge their use. Adding a row for every step where AI was used.

| Date | Step | AI tool | What it generated | Reviewed by | Problems found / changes made |
|---|---|---|---|---|---|
| 2026-12-02 | 1. Project skeleton | Claude (Anthropic) | Flask app factory, home page, health check, templates, CSS, pytest setup, smoke tests, README | Arslan | Read all the files and ran 3 tests and all passed |


| 2026-12-03 | 2. CI workflow | Claude (Anthropic) + Arslan | GitHub Actions workflow (lint and test jobs, test and coverage reports), ruff config, README CI section | Arslan | Read ci.yml, ran ruff and pytest locally, all passed and works. |
