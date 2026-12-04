# AI use log

The brief allows AI tools but requires us to review and validate their output
and to acknowledge their use. Adding a row for every step where AI was used.

| Date | Step | AI tool | What it generated | Reviewed by | Problems found / changes made |
|---|---|---|---|---|---|
| 2026-12-02 | 1. Project skeleton | Claude (Anthropic) | Flask app factory, home page, health check, templates, CSS, pytest setup, smoke tests, README | Arslan | Read all the files and ran 3 tests and all passed |


| 2026-12-03 | 2. CI workflow | Claude (Anthropic) + Arslan | GitHub Actions workflow (lint and test jobs, test and coverage reports), ruff config, README CI section | Arslan | Read ci.yml, ran ruff and pytest locally, all passed and works. |

| 2026-12-04 | 3. Database and seed data | Claude (Anthropic) | SQLAlchemy models (users, equipment, bookings, faults, maintenance), init-db and seed commands, synthetic sample data, test fixture and seed check, data model diagram | Arslan | Read models.py and seed.py. Ran ruff (passed), pytest (4 passed) and the seed command (5 users, 10 equipment). Checked in flask shell that check_password accepts the right password and rejects a wrong one, and that only a hash is stored. Limitations found: (1) allowed values for roles and statuses are not enforced by the database, so any text is accepted (e.g. role "superadmin"); (2) deleting equipment also deletes its bookings, fault reports and maintenance history. Both recorded as GitHub issues and risks to test. |