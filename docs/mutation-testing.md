# Mutation testing and coverage (Arslan)

**Version:** v1 (9 December 2026)
**Author:** Arslan

## 1. Purpose

Coverage shows which lines the tests run. It does not show whether the tests would notice if those lines were wrong. Mutation testing checks that: mutmut makes many small changes to the code (mutants), for example `<` to `<=` or `and` to `or`, and runs the tests against each one. If a test fails, the mutant is **killed**. If all tests still pass, the mutant **survived**, which means a mistake like that could reach users without any test failing.

## 2. Set-up

| Item | Value |
|---|---|
| Tool | mutmut 3.10.0 (settings in `setup.cfg`) |
| Where it runs | GitHub Actions, workflow "Mutation testing" (`.github/workflows/mutation.yml`), Ubuntu, Python 3.12. Runs on pushes to `main` and `Arslan` that change `app/` or `tests/`, and by hand from the Actions tab |
| Report | `tools/mutation_summary.py` writes the score, a table per function and the change made by every surviving mutant; shown on the run's Summary page and saved as the `mutation-report` artifact |
| Score | (killed + timeout) / (total - skipped), the same formula as mutmut's own badge |
| Quality gate | The workflow fails if the score is below **90%**. These functions protect access control, account lockout, redirects and booking integrity, so the bar is high; it is below 100% because equivalent mutants (changes that cannot change behaviour) can never be killed |
| Local run (optional) | `python -m mutmut run`, then `python -m mutmut browse`. Works on Windows but is slower there, because mutmut starts a new Python process for every mutant |

**Scope (Arslan's area):**

| Module | Functions mutated | Requirements |
|---|---|---|
| `app/permissions.py` | `can` | R6.2 |
| `app/status.py` | `is_allowed_transition`, `next_statuses`, `change_status` | R5.2, R5.3 |
| `app/booking.py` | `overlaps`, `find_clash`, `booking_errors`, `parse_date_time` | R2.2 to R2.6 |
| `app/auth.py` | `is_locked`, `register_failed_login`, `is_safe_redirect` | R6.1, R6.6 |
| `app/users.py` | `validate_new_user` | R6.5 |

**How each surviving mutant is handled:**

1. **Equivalent:** the change cannot change behaviour for any input. Recorded with the reason; no test is possible.
2. **Test gap:** a new test is written. Its expected result comes from the requirement or the threat model, not from the mutant, so the test checks the behaviour users need rather than the exact code. The run is repeated to confirm the mutant is now killed.
3. **Accepted:** the code cannot be reached from the app, or the risk is too low to justify a test. The reason is recorded.

## 3. Results

Added after the first run in CI (baseline), then after any new tests.
