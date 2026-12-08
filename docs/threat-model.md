# Threat model (STRIDE)

**Version:** v1 (8 December 2026)
**Scope:** login and user roles, equipment status and booking

## 1. System overview

The Laboratory Equipment System is a web application used by three kinds of users: admins, technicians and academic staff. Users log in to see equipment status, book equipment and manage bookings; technicians and admins also change equipment status, and admins manage users.

Data flow: browser (admin, technician, staff) -> HTTP -> Flask app (login, permissions, status, booking) -> SQLite database (users, equipment, bookings, faults, maintenance tasks)

## 2. Assets

| Asset | Why it matters |
|---|---|
| User accounts and password hashes | If an account is taken over, an attacker can act with that user's role; an admin account controls all users |
| Bookings | Wrong, cancelled or hidden bookings waste lab time and cause clashes between users |
| Equipment status | Wrong status can send people to broken equipment or hide equipment that is available |
| Logs | Needed to investigate problems and prove who did what; must not leak personal data |

## 3. Trust boundary and entry points

- **Trust boundary:** between the browser and the Flask app. Everything the browser sends (form fields, addresses, cookies) can be changed by the user, so the server must check it.
- **Entry points:** `/login`, `/logout`, `/users/`, `/users/new`, `/status/`, `/status/<id>`, `/bookings/`, `/bookings/new`, `/bookings/<id>/cancel`

## 4. Threats

| STRIDE | Threat in our app | Asset | Control in place | How it is tested | Result | Risk |
|---|---|---|---|---|---|---|
| S: Spoofing | Guessing a password by trying many times (brute force) | User accounts | None: no lockout or delay; only a generic error message | Known-issue test TC-K-01; manual check of 10 wrong attempts | Vulnerable (confirmed in review); fix planned as R6.6 | R-04 |
| S: Spoofing | Someone uses a computer left logged in | User accounts | Logout button; session cookie is HttpOnly and SameSite=Lax | Manual idle check | Vulnerable (confirmed); accepted for this release | R-05 |
| S: Spoofing | After login, the user is sent to an attacker's site through `?next=` (phishing) | User accounts | `?next=` only accepts addresses on this site (`is_safe_redirect`) | TC-SEC-04, TC-SEC-05 | (after testing) | R-29 |
| T: Tampering | Editing the status form in the browser (F12) to send a change the rules refuse | Equipment status | The server re-checks every change against the allowed transitions | TC-SEC-02 | (after testing) | R-23 |
| T: Tampering | Changing the booking number in a cancel request to cancel someone else's booking (IDOR) | Bookings | The server checks the booking belongs to the user unless they are an admin | TC-SEC-01 | (after testing) | R-19 |
| T: Tampering | Another website submits a form on a logged-in user's behalf (CSRF) | Bookings, equipment status, user accounts | CSRF token on every form (Flask-WTF) | TC-SEC-07 | (after testing) | R-28 |
| R: Repudiation | No lasting record of who changed an equipment status | Equipment status, logs | None: changes are only printed to the console in debug mode | Known-issue test TC-K-03 | Vulnerable (confirmed); fix planned as R8.1 | R-11 |
| I: Information disclosure | The email typed at login, or a password typed into the email box, is written to the log | Logs, user accounts | None | Known-issue test TC-K-02 | Vulnerable (confirmed); fix planned as R8.2 | R-10 |
| I: Information disclosure | Login messages reveal which emails have accounts | User accounts | The same message for a wrong email and a wrong password | TC-SEC-08 | (after testing) | R-03 |
| I: Information disclosure | Staff see other people's bookings | Bookings | The booking list is filtered by owner unless the user is an admin | TC-SEC-09 | (after testing) | R-20 |
| I: Information disclosure | Password hashes leak and are reversed | User accounts | Passwords stored only as salted hashes | TC-U-17 | (after testing) | R-12 |
| D: Denial of service | Many requests at once make pages slow or unavailable | All | None beyond the web server | JMeter load test | (after testing) | R-31 |
| D: Denial of service | Many simultaneous booking requests create double-bookings | Bookings | Clash check before saving | JMeter concurrency experiment | (after testing) | R-22 |
| E: Elevation of privilege | A staff user types an admin address (`/users/`) to reach admin pages | User accounts | Role check on every protected page (`app/permissions.py`) | Decision table TC-R-01 to TC-R-32; TC-P-01 to TC-P-04; ZAP scan | (after testing) | R-01 |
| E: Elevation of privilege | Staff or a logged-out user changes equipment status | Equipment status | `change_status` permission on the status page | TC-S-18 to TC-S-20 | (after testing) | R-24 |

## 5. Summary

Most threats already have a control in the code, and these will be confirmed by the tests listed above. Three threats have no control and were confirmed during code review: brute-force password guessing (S), the missing audit trail (R) and personal data in the log (I). These are planned to be fixed as new requirements R6.6, R8.1 and R8.2, with tests written before the fixes. The missing inactivity timeout (S) is accepted as a residual risk for this release.
