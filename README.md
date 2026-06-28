# QA Automation Portfolio

A professional multi-system test automation framework built with **Python**, **Playwright**, and **pytest**. Designed to be scalable — adding a new system requires no changes to existing code.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.60-green?logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-9.1-orange?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## Systems Under Test

| System | UI Tests | API Tests |
|---|---|---|
| Daftrix | Login, Dashboard | Authentication, Users |
| Digiscore | Login, Dashboard | Authentication, Scores |

---

## Project Structure

```
automation_test/
│
├── pages/                    # Page Object Model — one folder per system
│   ├── base_page.py          # Parent class for all page objects
│   ├── daftrix/
│   │   ├── login_page.py
│   │   └── dashboard_page.py
│   └── digiscore/
│       ├── login_page.py
│       └── dashboard_page.py
│
├── api_clients/              # HTTP API clients — one file per system
│   ├── base_client.py        # Parent class for all API clients
│   ├── daftrix_client.py
│   └── digiscore_client.py
│
├── data/                     # Test data — hybrid Python + JSON
│   ├── daftrix/
│   │   ├── users.py          # Simple credentials data
│   │   └── test_cases.json   # Parameterized test scenarios
│   └── digiscore/
│       ├── users.py
│       └── test_cases.json
│
├── tests/
│   ├── conftest.py           # Global fixtures: screenshot on failure
│   ├── daftrix/
│   │   ├── conftest.py       # Daftrix-specific fixtures
│   │   ├── test_ui/
│   │   │   └── test_login.py
│   │   └── test_api/
│   │       └── test_auth.py
│   └── digiscore/
│       ├── conftest.py
│       ├── test_ui/
│       │   └── test_login.py
│       └── test_api/
│           └── test_auth.py
│
├── reports/                  # Auto-generated (not committed to git)
│   ├── html/
│   └── screenshots/
│
├── .env                      # Credentials for all systems (not committed)
├── .env.example              # Template — copy and fill in your values
├── pytest.ini                # pytest configuration
├── Makefile                  # Short commands
└── requirements.txt          # Dependencies
```

---

## Design Patterns

### Page Object Model
Browser interactions are separated from test logic. Each page is represented as a class with its own locators and actions.

```python
# pages/daftrix/login_page.py
class LoginPage(BasePage):
    _EMAIL    = "#email"
    _PASSWORD = "#password"
    _SUBMIT   = "button[type='submit']"

    def navigate(self):
        self.page.goto("/login")
        return self

    def login(self, email, password):
        self.page.fill(self._EMAIL, email)
        self.page.fill(self._PASSWORD, password)
        self.page.click(self._SUBMIT)
        return self
```

### API Client Pattern
API calls are separated from test logic. Each system has its own client class.

```python
# api_clients/daftrix_client.py
class DaftrixClient(BaseClient):
    def login(self, email, password):
        return self.session.post(f"{self.base_url}/api/login", json={
            "email": email,
            "password": password
        })
```

### Hybrid Test Data
Simple data uses Python files (no file I/O needed). Large parameterized datasets use JSON.

```python
# data/daftrix/users.py — simple credentials
VALID_USER   = {"email": "user@daftrix.com", "password": "secret123"}
INVALID_USER = {"email": "wrong@mail.com",   "password": "wrongpass"}
```

```json
// data/daftrix/test_cases.json — parameterized scenarios
[
  {"email": "", "password": "secret123", "error": "Email tidak boleh kosong"},
  {"email": "user@mail.com", "password": "123", "error": "Password minimal 8 karakter"}
]
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- Git

### Setup

**1. Clone the repository**
```bash
git clone https://github.com/username/automation_test.git
cd automation_test
```

**2. Create and activate virtual environment**
```bash
python -m venv myvenv

# Windows
myvenv\Scripts\activate

# Mac / Linux
source myvenv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Install Playwright browsers**
```bash
playwright install chromium
```

**5. Set up environment variables**
```bash
cp .env.example .env
# Open .env and fill in your credentials
```

---

## Running Tests

### Using Make (recommended)
```bash
make test              # Run all tests
make test-daftrix      # Run daftrix tests only
make test-digiscore    # Run digiscore tests only
make test-smoke        # Run smoke tests only
make test-api          # Run API tests only
make test-ui           # Run UI tests only
make test-headed       # Run UI tests with visible browser
```

### Using pytest directly
```bash
pytest                                                          # All tests
pytest tests/daftrix/                                          # One system
pytest -m smoke                                                # Smoke tests
pytest -m api                                                  # API tests only
pytest --headed --slowmo=500                                   # Debug mode
pytest --html=reports/html/report.html --self-contained-html  # With report
```

---

## Test Report

HTML report is automatically generated after every test run at:
```
reports/html/report.html
```

Screenshots are automatically captured on test failure at:
```
reports/screenshots/<test_name>.png
```

---

## Adding a New System

The framework is built to scale. To add a new system, follow these 5 steps — no changes to existing code required:

**1.** Create page objects
```
pages/<system>/login_page.py
pages/<system>/dashboard_page.py
```

**2.** Create API client
```
api_clients/<system>_client.py
```

**3.** Create test files
```
tests/<system>/conftest.py
tests/<system>/test_ui/
tests/<system>/test_api/
```

**4.** Create test data
```
data/<system>/users.py
data/<system>/test_cases.json
```

**5.** Add credentials to `.env`
```
<SYSTEM>_BASE_URL=https://
<SYSTEM>_API_URL=https://
<SYSTEM>_USERNAME=
<SYSTEM>_PASSWORD=
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| [Playwright](https://playwright.dev/python/) | Browser automation |
| [pytest](https://pytest.org) | Test framework |
| [pytest-playwright](https://pypi.org/project/pytest-playwright/) | Playwright integration for pytest |
| [requests](https://requests.readthedocs.io) | HTTP API testing |
| [pytest-html](https://pypi.org/project/pytest-html/) | HTML test reports |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## Author

**Robby** — [GitHub](https://github.com/robby-fa) · [Email](mailto:robbyfirdauzy@gmail.com)
