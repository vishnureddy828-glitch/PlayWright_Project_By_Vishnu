# Playwright Python Test Automation Framework

A clean, scalable UI test automation framework built with **Playwright** and
**pytest**, following the **Page Object Model (POM)** pattern. Ready to use
as-is against the [SauceDemo](https://www.saucedemo.com) sample site, and
easy to point at your own application.

## ✨ Features

- Page Object Model for maintainable, readable tests
- Centralized config via environment variables / `.env`
- Auto screenshot-on-failure
- HTML test reports (`pytest-html`)
- Optional Allure reporting support
- Parallel test execution (`pytest-xdist`)
- Cross-browser: Chromium, Firefox, WebKit
- Pytest markers for suite selection (`smoke`, `regression`, `ui`, `api`)
- GitHub Actions CI running the suite on every push/PR, across all 3 browsers

## 📁 Project Structure

```
playwright-python-framework/
├── .github/workflows/tests.yml   # CI pipeline
├── config/
│   └── config.py                 # Centralized, env-driven configuration
├── pages/
│   ├── base_page.py              # Shared Playwright actions/assertions
│   └── login_page.py             # Example page object
├── tests/
│   ├── conftest.py               # Fixtures: browser config, page objects, screenshots
│   └── test_login.py             # Example test suite
├── utils/
│   └── logger.py                 # Shared logging setup
├── pytest.ini                    # Pytest configuration & markers
├── requirements.txt
├── .env.example
└── .gitignore
```

## 🚀 Getting Started

### 1. Clone and install

```bash
git clone <your-repo-url>
cd playwright-python-framework
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install --with-deps
```

### 2. Configure environment (optional)

```bash
cp .env.example .env
# edit .env with your own BASE_URL / credentials
```

### 3. Run tests

```bash
# Run everything, headless, chromium (defaults)
pytest

# Run a specific suite
pytest -m smoke
pytest -m regression

# Run headed, in a specific browser, slowed down for debugging
pytest --headed --browser firefox --slowmo 300

# Run in parallel across 4 workers
pytest -n 4

# Run a single test file
pytest tests/test_login.py
```

HTML report is generated at `reports/report.html` after each run.
Failure screenshots land in `reports/screenshots/`.

## 🧱 Writing New Tests

1. **Add a page object** in `pages/` (inherit `BasePage`), defining selectors
   and actions for that screen.
2. **Add a fixture** for it in `tests/conftest.py` if you'll reuse it across
   tests.
3. **Write the test** in `tests/`, calling only page-object methods —
   keep raw selectors out of test files.
4. **Tag it** with an appropriate marker (`@pytest.mark.smoke`, etc.).

## 🔧 CI

`.github/workflows/tests.yml` runs the suite on every push/PR to `main`
across Chromium, Firefox, and WebKit, and uploads the HTML report + failure
screenshots as build artifacts. Override the target environment by setting
a repository variable `BASE_URL` in GitHub → Settings → Secrets and
variables → Actions → Variables.

## 📤 Publishing to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Playwright Python framework"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 🗺️ Extending the Framework

- **API tests**: add a `test_*.py` under `tests/`, use Playwright's
  `APIRequestContext` or `requests`, tag with `@pytest.mark.api`.
- **Test data**: add a `data/` folder with JSON/YAML fixtures loaded via a
  pytest fixture.
- **Allure reports**: run with `pytest --alluredir=allure-results`, then
  `allure serve allure-results`.
