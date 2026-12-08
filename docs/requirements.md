# Requirements

Detailed requirements for the Laboratory Equipment and Maintenance Management
System, based on the eight areas in the assessment brief. Each requirement has
an ID so that risks and tests can refer to it (traceability).

Sections for inventory (R1), fault reporting (R3), maintenance (R4),
reporting (R7) and data management (R8) are added as those features are built.

## R6 User roles and access

- R6.1 Users must log in with email and password to use any page except Home and Login.
- R6.2 There are three roles: admin, technician and staff. Permissions are in the table below.
- R6.3 A logged-in user without permission gets "403 Forbidden". A user who is not logged in is sent to the login page.
- R6.4 A wrong email or password shows the same message: "Invalid email or password".
- R6.5 Admins can add users. Name: required, at most 100 characters. Email: valid format, at most 120 characters, not already used. Role: admin, technician or staff. Password: at least 8 characters.
- R6.6 After 5 failed logins in a row for the same account, that account cannot log in for 15 minutes, even with the correct password. The login page shows "This account is temporarily locked. Try again later." A successful login resets the count. (Added after review finding: issue #7.)

| Action | Admin | Technician | Staff | Not logged in |
|---|---|---|---|---|
| View equipment | Yes | Yes | Yes | No |
| Add / edit / delete equipment | Yes | No | No | No |
| Change equipment status | Yes | Yes | No | No |
| Book equipment | Yes | Yes | Yes | No |
| Cancel own booking | Yes | Yes | Yes | No |
| Cancel someone else's booking | Yes | No | No | No |
| Report a fault | Yes | Yes | Yes | No |
| Manage maintenance tasks | Yes | Yes | No | No |
| View reports | Yes | Yes | No | No |
| Manage users | Yes | No | No | No |

In the code, this table is `PERMISSIONS` in `app/permissions.py`.

## R2 Equipment booking

- R2.1 Any logged-in user can book equipment.
- R2.2 The start must be in the future, and the end must be after the start.
- R2.3 A booking can be at most 8 hours long.
- R2.4 A booking must not overlap another active booking for the same equipment. Starting exactly when another ends is allowed.
- R2.5 Only equipment with status "available" or "booked" can be booked.
- R2.6 Users can cancel their own bookings; admins can cancel any booking. Cancelled bookings no longer block that time.
- R2.7 A booking starts and ends on the same day. The purpose is optional and at most 200 characters.
- R2.8 Admins see all bookings; technicians and staff see only their own.

## R5 Equipment status

- R5.1 Statuses: available, booked, under_maintenance, out_of_service.
- R5.2 Allowed changes:
  - available to booked, under_maintenance or out_of_service
  - booked to available or under_maintenance
  - under_maintenance to available or out_of_service
  - out_of_service to under_maintenance
- R5.3 Any other change, including to the same status, is rejected with a message.
- R5.4 Only admins and technicians can change status.

## R8 Data management (security and audit)

- R8.1 Status changes, bookings, cancellations, user creation and logins are recorded in a lasting audit trail showing who did what and when. (Added after review finding)
- R8.2 Logs must not contain the full email address or password typed at login. (Added after review finding)
