# QA Automation Portfolio

Automated test suite demonstrating end-to-end QA engineering practices: UI automation with the Page Object Model, API testing, CI/CD, and containerized execution.

![CI](https://github.com/dianaoanasft/qa-automation-portfolio/actions/workflows/ci.yml/badge.svg)

## What this project demonstrates

This repo is a practical showcase of automated testing skills, built against two public demo applications:

- **UI testing** — [SauceDemo](https://www.saucedemo.com), covering login (positive and negative), cart management, and a full checkout journey, using **Playwright** with **Pytest**, structured with the **Page Object Model**.
- **API testing** — [Restful Booker](https://restful-booker.herokuapp.com), covering authentication, full CRUD on bookings, and JSON schema validation of responses.
- **CI/CD** — every push runs the full suite automatically via **GitHub Actions**, with UI and API tests as two parallel jobs and HTML reports published as run artifacts.
- **Containerization** — the entire suite runs identically in **Docker**, via a single `docker compose up --build`.

## Tech stack

| Layer | Tool |
|---|---|
| Test runner | Pytest |
| Browser automation | Playwright (Python, sync API) |
| API client | Requests |
| Schema validation | jsonschema |
| Reporting | pytest-html |
| CI/CD | GitHub Actions |
| Containerization | Docker / Docker Compose |

## Project structure
```
qa-automation-portfolio/
├── .github/workflows/ci.yml   # CI pipeline: parallel API + UI jobs
├── pages/                      # Page Object Model
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── api_client/
│   └── booking_client.py       # Thin HTTP client wrapping the Restful Booker API
├── config/
│   └── config.py                # Centralised, environment-driven configuration
├── tests/
│   ├── ui/                      # Playwright fixtures + UI test suite
│   └── api/                      # API client fixture + API test suite
├── conftest.py                   # Shared root-level pytest config (--headed flag)
├── pytest.ini
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## Architecture notes

**Page Object Model.** Every SauceDemo screen has a dedicated class in `pages/`, all inheriting from a shared `BasePage`. Tests only ever call business-level methods (`login_page.login(...)`, `inventory_page.add_to_cart(...)`) — no CSS selector ever appears in a test file. If the site's markup changes, exactly one file needs updating.

**Layered fixtures.** `conftest.py` files are split by scope: a root-level one for suite-wide concerns (a custom `--headed` CLI flag), `tests/ui/conftest.py` for the Playwright browser/context/page fixture chain, and `tests/api/conftest.py` for an authenticated API client. Pytest resolves these automatically based on a test's location, so UI tests never pull in API-only setup and vice versa.

**Locator strategy.** UI locators prefer SauceDemo's `data-test` attributes over CSS classes or XPath, since attributes purpose-built for automation are far less likely to change than styling-driven classes.

**Test data factories.** API tests build request payloads through a small factory function (`_sample_booking(**overrides)`) with sensible defaults, so each test only specifies the field it actually cares about.

## Getting started

### Prerequisites
- Python 3.10+
- Git

### Setup
```bash
git clone https://github.com/dianaoanasft/qa-automation-portfolio.git
cd qa-automation-portfolio

python -m venv .venv
.venv\Scripts\activate 

pip install -r requirements.txt
python -m playwright install chromium

cp .env .env 
```

## Running the tests

```bash
pytest                       # everything
pytest tests/ui              # UI suite only
pytest tests/api             # API suite only
pytest -m smoke              # fast subset only
pytest --headed              # UI tests with a visible browser window
pytest --html=report.html --self-contained-html   # generate an HTML report
```

## Running via Docker

No local Python setup required — everything runs inside the container:

```bash
docker compose up --build
```

The HTML report is written to `reports/report.html` on the host machine via a mounted volume, viewable in any browser once the run finishes.

## CI/CD pipeline

Every push and pull request against `main` triggers [`.github/workflows/ci.yml`](.github/workflows/ci.yml), which runs two jobs in parallel:

- **api-tests** — installs dependencies and runs the API suite (no browser needed).
- **ui-tests** — installs dependencies, installs Chromium, and runs the full UI suite headless.

Both jobs upload their HTML report as a downloadable workflow artifact, even on failure.

## Test coverage summary

| Area | Scenarios |
|---|---|
| Login | Valid login, locked-out user error handling |
| Cart | Add item, view cart contents, remove item |
| Checkout | Full purchase journey end-to-end |
| Auth | Valid token issuance, invalid credentials rejected |
| Booking CRUD | Create (+ schema validation), read, update, delete (+ post-delete 404) |

## Possible next steps

- Cross-browser runs (Firefox, WebKit) via a Pytest parametrized fixture
- Parallel test execution with `pytest-xdist`
- Visual regression testing
- Allure reporting for richer historical trend data

## Author

Diana — QA Engineer. [https://www.linkedin.com/in/oana-diana-vrote-20b29913b/](#). [GitHub](https://github.com/dianaoanasft)