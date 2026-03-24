# Ford Dealer Selenium Test Suite

Selenium-based end-to-end tests for **briarwoodford.com**, built with **Python, Selenium WebDriver, and pytest** using the **Page Object Model (POM)** pattern.

This project automates several core user flows on a dealership website, including homepage validation, inventory browsing, and contact page interactions.

---

## Tech Stack

* Python
* Selenium WebDriver
* PyTest
* Page Object Model architecture

---

## Key Design Decisions

* **Page Object Model** used to separate test logic from UI locators and interactions
* **Explicit waits** implemented to reduce flaky tests and handle dynamic page loading
* **PyTest fixtures** used to manage WebDriver lifecycle and configuration
* Tests structured to validate **real user workflows**

---

## Test Coverage

| File                | What it tests                                                                                |
| ------------------- | -------------------------------------------------------------------------------------------- |
| `test_homepage.py`  | Page title, URL validation, phone number presence/format, logo visibility                    |
| `test_inventory.py` | New and used inventory pages load, vehicle cards present, navigation to vehicle detail pages |
| `test_contact.py`   | Contact form interactions *(in progress)*                                                    |

---

## Project Structure

```
ford_test/
├── conftest.py          # pytest fixtures (Chrome WebDriver setup)
├── pages.py             # Page Object classes
├── test_homepage.py     # Homepage tests
├── test_inventory.py    # New and used inventory tests
├── test_contact.py      # Contact page tests
└── requirements.txt     # Dependencies
```

---

## Page Objects

| Class               | URL                               |
| ------------------- | --------------------------------- |
| `BasePage`          | Shared helpers (open, find, wait) |
| `HomePage`          | `/`                               |
| `NewInventoryPage`  | `/searchnew.aspx`                 |
| `UsedInventoryPage` | `/searchused.aspx`                |
| `VehicleDetailPage` | Dynamic vehicle detail pages      |

---

## Setup

**Prerequisites**

* Python 3
* Google Chrome
* ChromeDriver available on your system `PATH`

Create a virtual environment and install dependencies:

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Running Tests

Run all tests (opens a visible Chrome window):

```
pytest
```

Run headless:

```
pytest --headless
```

Run a specific test file:

```
pytest test_homepage.py
```

Verbose output:

```
pytest -v
```

---

## Future Improvements

* Expand contact form test coverage
* Add additional assertions for inventory filtering and vehicle detail pages
* Integrate test reporting (e.g., Allure or HTML reports)
* Add CI pipeline for automated test runs
