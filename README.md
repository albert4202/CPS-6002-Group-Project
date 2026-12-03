# Laboratory Equipment and Maintenance Management System

CPS6002 Software Testing and Quality Assurance, Assessment 2.

This web application is the **system under test** for our group's software
testing project. It manages laboratory equipment, bookings, fault reports and
maintenance for different types of users.

## Technology

- **Python 3.10 or newer**
- **Flask**: web framework
- **pytest** and **pytest-cov**: automated tests and code coverage

## Setup

### Windows (PowerShell or Command Prompt)

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
copy .env.example .env
```

### macOS / Linux

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

Then open `.env` and replace the `SECRET_KEY` value with a long random string.

## Run the application

```
flask --app app run --debug
```

Open http://127.0.0.1:5000 in a browser. Press `Ctrl+C` to stop it.

## Run the tests

```
pytest
```

With a coverage report:

```
pytest --cov=app --cov-report=term-missing
```

## Project structure

```
app/                 application code
  __init__.py        application factory (create_app)
  routes.py          general pages (home, health check)
  templates/         HTML templates
  static/            CSS
tests/               automated tests
  conftest.py        shared test fixtures
docs/                planning and evidence (AI use log, test plan, risk register)
config.py            settings, read from environment variables
```

## Data and secrets

The repository contains no passwords, API keys or personal data. Local
settings go in `.env`, which is git-ignored. All test data is synthetic.

## Use of AI

Parts of this application were generated with AI assistance (Claude, by
Anthropic) and then reviewed, tested and changed by the group. Details of what
was generated and what we changed are recorded in `docs/ai-use-log.md`.
