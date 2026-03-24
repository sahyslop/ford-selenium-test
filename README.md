# Briarwood Ford UI Test Suite

Selenium-based end-to-end tests for [briarwoodford.com](https://www.briarwoodford.com), built with pytest and the Page Object Model pattern.

## Structure

```
ford_test/
├── conftest.py          # pytest fixtures (Chrome WebDriver setup)
├── pages.py             # Page Object classes
├── test_homepage.py     # Homepage tests
├── test_inventory.py    # New and used inventory tests
├── test_contact.py      # Contact page tests
└── requirements.txt     # Dependencies
```

## Setup

**Prerequisites:** Python 3, Google Chrome, and [ChromeDriver](https://googlechromelabs.github.io/chrome-for-testing/) on your PATH.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running Tests

```bash
# Run all tests (opens a visible Chrome window)
pytest

# Run headless (no browser window)
pytest --headless

# Run a specific test file
pytest test_homepage.py

# Verbose output
pytest -v
```

## Test Coverage

| File | What it tests |
|------|---------------|
| `test_homepage.py` | Page title, URL, phone number presence/validity, logo visibility |
| `test_inventory.py` | New inventory page loads, vehicle cards present, clicking through to detail pages; used inventory page loads, vehicle cards present, new vs. used URLs differ |
| `test_contact.py` | *(in progress)* |

## Page Objects (`pages.py`)

| Class | URL |
|-------|-----|
| `BasePage` | Shared helpers (open, find, wait) |
| `HomePage` | `/` |
| `NewInventoryPage` | `/searchnew.aspx` |
| `UsedInventoryPage` | `/searchused.aspx` |
| `VehicleDetailPage` | Dynamic VDP URL after clicking a vehicle |
