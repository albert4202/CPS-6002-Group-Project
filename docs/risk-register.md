# Risk register

**Version:** v1 (8 December 2026)
**Areas covered:** user roles (R6), booking (R2), equipment status (R5), security and audit (R8.1, R8.2)

## How risks are scored

- **Likelihood (L):** 1 = very unlikely, 2 = unlikely, 3 = possible, 4 = likely, 5 = almost certain or already observed
- **Impact (I):** 1 = cosmetic, 2 = minor inconvenience, 3 = wrong data or a blocked task, 4 = security or data-integrity problem, 5 = serious breach or data loss
- **Score** = L x I. **High:** 15 to 25. **Medium:** 8 to 14. **Low:** 1 to 7.
- High risks are tested first and most deeply. The register is re-scored after testing (v2) and before the release decision (v3).
- **Status:** Open (not yet tested), Closed (tested, no defect), Mitigated (defect fixed and regression-tested), Accepted (residual risk, not fixed in this release)
- Risks already confirmed during code review have likelihood 5.

## Risks

| ID | Risk (what could go wrong) | Requirement | Source | L | I | Score | Priority | How it is tested | Issue | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | A staff or technician user can do admin-only actions, e.g. open the Users page | R6.2 | Requirements | 3 | 5 | 15 | High | Decision table (unit); page access per role (integration); ZAP scan | | Open |
| R-02 | Pages can be used without logging in | R6.1, R6.3 | Requirements | 2 | 5 | 10 | Medium | Logged-out access to each page (integration) | | Open |
| R-03 | Login messages reveal which email addresses have accounts | R6.4 | Requirements | 2 | 3 | 6 | Low | Wrong password vs unknown email give the same message and status (integration) | | Open |
| R-04 | Brute-force password guessing: no lockout after repeated failed logins | R6.6 | Code review | 5 | 5 | 25 | High | Known-issue test (xfail until fixed); manual 10-attempt check | #7 | Open (fix planned) |
| R-05 | An unattended logged-in computer can be used by someone else: no inactivity timeout | R6.1 | Code review | 4 | 3 | 12 | Medium | Manual idle check (confirmed in review) | #8 | Accepted |
| R-06 | Weak passwords accepted: the only rule is length (e.g. "aaaaaaaa") | R6.5 | Code review | 4 | 3 | 12 | Medium | Password length boundaries (unit); manual check (confirmed in review) | #14 | Accepted |
| R-07 | Admins cannot edit, deactivate or reset users, so leavers keep access | R6.5 | Code review | 3 | 3 | 9 | Medium | Manual check (confirmed in review) | #15 | Accepted |
| R-08 | Invalid data accepted by the Add user form | R6.5 | Requirements | 3 | 3 | 9 | Medium | EP and BVA on every field (unit); form submission (integration) | | Open |
| R-09 | Invalid roles or statuses accepted, because the database does not enforce allowed values | R6.2, R5.1 | Code review | 3 | 4 | 12 | Medium | Invalid role through the form (unit); invalid status value (unit) | #3 | Open |
| R-10 | The email typed at login (or a password typed by mistake) is written to the log | R8.2 | Code review | 5 | 3 | 15 | High | Known-issue test (xfail until fixed) | #16 | Open (fix planned) |
| R-11 | No lasting audit trail: nobody can prove who changed a status | R8.1 | Code review | 5 | 3 | 15 | High | Known-issue test (xfail until fixed) | #10 | Open (fix planned) |
| R-12 | Passwords stored in plain text | R6.1 | Requirements | 1 | 5 | 5 | Low | Stored value is a hash, not the password (unit) | | Open |
| R-13 | An overlapping booking is accepted | R2.4 | Requirements | 3 | 4 | 12 | Medium | BVA on booking times (unit); clash through the form (integration) | | Open |
| R-14 | A back-to-back booking is wrongly refused | R2.4 | Requirements | 3 | 2 | 6 | Low | BVA: touching before and after (unit) | | Open |
| R-15 | A booking longer than 8 hours is accepted | R2.3 | Requirements | 2 | 2 | 4 | Low | BVA: 8h00 vs 8h01 (unit) | | Open |
| R-16 | A booking in the past, of zero length or ending before it starts is accepted | R2.2 | Requirements | 2 | 3 | 6 | Low | BVA on start and end times with a fixed "now" (unit) | | Open |
| R-17 | Equipment under maintenance or out of service can be booked | R2.5 | Requirements | 2 | 3 | 6 | Low | EP on equipment status (unit); equipment list in the form (integration) | | Open |
| R-18 | Cancelled bookings still block the time | R2.6 | Requirements | 2 | 2 | 4 | Low | Booking over a cancelled slot (unit) | | Open |
| R-19 | A user can cancel someone else's booking by changing the booking number (IDOR) | R2.6 | Threat model | 3 | 4 | 12 | Medium | Cancel request for another user's booking (integration); manual F12 check | | Open |
| R-20 | Staff can see other people's bookings | R2.8 | Requirements | 2 | 3 | 6 | Low | Booking list as staff vs admin (integration) | | Open |
| R-21 | Invalid booking input (bad date, purpose over 200 characters, unknown equipment) is accepted or crashes the page | R2.7 | Requirements | 2 | 2 | 4 | Low | Form submissions with invalid input (integration) | | Open |
| R-22 | Double-booking when many users book the same slot at the same moment | R2.4 | Threat model | 3 | 4 | 12 | Medium | JMeter concurrency experiment | | Open |
| R-23 | A status change not allowed by the rules is accepted | R5.2, R5.3 | Requirements | 3 | 3 | 9 | Medium | State transition testing, all 16 pairs (unit); tampered form (integration) | | Open |
| R-24 | Staff or a logged-out user can change a status | R5.4 | Requirements | 2 | 4 | 8 | Medium | Status change as each role (integration) | | Open |
| R-25 | Bookings stay active when equipment goes out of service or under maintenance | R2.5, R5 | Code review | 4 | 3 | 12 | Medium | Manual check (confirmed in review) | #11 | Accepted |
| R-26 | "Booked" status is not linked to real bookings, so the status page can mislead | R5.1 | Code review | 5 | 2 | 10 | Medium | Manual check (confirmed in review) | #12 | Accepted |
| R-27 | Deleting equipment also deletes its bookings, faults and maintenance history | R1, R8 | Code review | 3 | 4 | 12 | Medium | To test when equipment deletion exists (inventory feature) | #4 | Open |
| R-28 | Forms can be submitted from another website (CSRF) | R6.1 | Threat model | 2 | 4 | 8 | Medium | Form submitted without a CSRF token is refused (integration) | | Open |
| R-29 | Login redirects to an outside website through ?next= (open redirect) | R6.1 | Threat model | 2 | 3 | 6 | Low | Outside addresses in ?next= are ignored (integration) | | Open |
| R-30 | Logout can be triggered by a link (GET request) | R6.1 | Threat model | 2 | 1 | 2 | Low | Logout by GET is refused (integration) | | Open |
| R-31 | Pages become too slow under load | R8 | Threat model | 2 | 3 | 6 | Low | JMeter load test (10, 50, 100 users) | | Open |

## Summary of v1

- **High (4):** R-01 role bypass, R-04 brute force, R-10 email in log, R-11 no audit trail; these are tested first. R-04, R-10 and R-11 are confirmed and will be fixed, with tests written before the fixes.
- **Medium (15)** and **Low (12):** covered by unit, integration, security and performance tests.
- **Accepted for this release (5):** R-05, R-06, R-07, R-25, R-26. They are recorded here as residual risks for the release decision.
