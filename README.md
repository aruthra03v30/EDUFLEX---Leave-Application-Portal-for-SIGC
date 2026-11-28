# EDUFLEX — SIGC Leave Application Portal

EDUFLEX is a student leave workflow project for Shrimati Indira Gandhi College. This repository contains a **runnable local demonstration** of the student submission and tutor/HOD review flow.

## Run the demo

No installation or backend setup is required.

1. Download or clone this repository.
2. Open `EDUFLEX.HTML` in a modern browser.
3. Choose a demo role: Student, Tutor, or HOD.
4. As Student, submit a sample leave request.
5. Switch to Tutor or HOD to update the corresponding approval status.

The demo stores sample records in the browser's localStorage. They remain in that browser until you clear the demo data.

## Implemented in this repository demo

- Student leave application form with date validation and automatic day count.
- Tutor and HOD review actions with separate statuses.
- Application list and status display.
- Local browser storage for demonstration.
- Automated smoke tests through GitHub Actions.

## Important limitations

- The local demo does not use Firebase, real login credentials, EmailJS, SMS, or live college records.
- Role selection is a demonstration control, **not secure authentication or authorization**.
- Do not enter real student, contact, or medical information.
- The former prototype contained a public student roster and hard-coded shared passwords. Those were removed from the repository version to avoid exposing personal data and credentials.
- A real college deployment requires authenticated accounts, server-enforced role permissions, database security rules, secure file storage, audit logs, and server-side notifications.

## Tests

Requires Python 3.10+:

```bash
python -m unittest discover -s tests -v
```

## Project files

- `EDUFLEX.HTML` — standalone local demo.
- `tests/test_portal.py` — basic portal structure and safety checks.
- `.github/workflows/portal-checks.yml` — automated checks.

## Author

**Aruthra V S** · [GitHub](https://github.com/aruthra03v30)
