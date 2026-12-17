# DemoQA UI Automation Tests

A Python and Selenium test automation project for the public [DemoQA](https://demoqa.com/) website. The tests exercise common browser workflows and use configurable test data to verify that UI actions produce the expected results.

## What the tests cover

- Browser alerts: standard, confirmation, and prompt dialogs.
- Browser windows and tabs: opening, switching between, and closing windows.
- Frames and nested frames: switching contexts and validating displayed text.
- Web tables: adding sample user records, verifying them, and deleting them.

The table test data uses synthetic names and reserved `example.com` email addresses.

## Structure and approach

- **Page Objects and components** encapsulate pages, forms, and UI controls.
- **Browser framework** provides browser creation, navigation, waits, alerts, frames, and tabs.
- **Configuration manager** loads browser settings and test data from JSON.
- **pytest** runs the tests and provides fixtures for browser setup and teardown.

## Configuration

- `configs/config.json` selects the browser, configures browser options and waits, sets the DemoQA base URL, and defines logging and generated-data settings.
- `test_data/test_data.json` contains synthetic table records and expected alert/frame text.
- Logs are written to `logs/` and are excluded from source control.

## Technology

- Python 3.13
- pytest
- Selenium WebDriver
- Chrome and Firefox
