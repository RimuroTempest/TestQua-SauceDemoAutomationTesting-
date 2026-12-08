# SauceDemo Automation Project

Automated testing framework for the SauceDemo e-commerce application
(https://www.saucedemo.com/), built with Python, Pytest, and Selenium WebDriver
using the Page Object Model.

**Course:** IT-TESTQUA31 - Testing and Quality Assurance
**Project:** Design and Implementation of an Automated Software Testing Framework
Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo
E-Commerce Application

## Technology stack

| Component | Tool |
|---|---|
| Language | Python 3.13 |
| Browser automation | Selenium WebDriver (Chrome) |
| Test runner | Pytest |
| Reporting | pytest-html |
| Design pattern | Page Object Model |
| IDE | PyCharm |

## Project structure

```
SauceDemo_Automation_Project/
├── config/config.py        # URL, users, timeouts, paths, headless option
├── pages/                  # Page objects (one per screen)
│   ├── base_page.py        # Shared actions with explicit waits
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── overview_page.py    # Overview and order completion
├── utilities/helpers.py    # Screenshot helpers
├── tests/                  # Test cases (added in Phase 2)
├── docs/                   # Documentation and development checks
├── reports/                # Generated HTML reports
├── screenshots/            # Failure screenshots
├── conftest.py             # Driver fixture and failure-screenshot hook
├── pytest.ini              # Pytest and report settings
└── requirements.txt
```

See `docs/PROJECT_FILE_MAP.md` for what each file does.

## Requirements

- Python 3.x
- Google Chrome
- Internet access (Selenium downloads the matching ChromeDriver on first run)

## Installation (Windows PowerShell)

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Running tests

```
pytest
```

Every run writes an HTML report to `reports/test_report.html`.
When a test fails, a screenshot is saved to `screenshots/` and embedded in the report.

Run a specific file:

```
pytest path\to\test_file.py -v
```

Run without a visible browser:

```
$env:HEADLESS="true"; pytest
```

## Notes

- The credentials in `config/config.py` are SauceDemo's public demo accounts,
  shown on the site's own login page. Never commit real credentials.
- Each test gets a fresh browser, so tests stay independent.
- Explicit waits are used throughout; there is no `time.sleep()`.

## Status

- Phase 1 (framework and technical documentation): framework verified,
  technical documentation in progress.
- Phase 2 (test case design, 50+ cases): not started.
- Phase 3 (execution and analysis): not started.

`docs/development_checks/` contains the scripts used to verify each framework
component while it was built.