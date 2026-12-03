# Student Registration Portal

A simple student registration form built with HTML, CSS, and JavaScript, with a browser-based automated test using Selenium and pytest.

## Features

- Collects a student's name, email address, phone number, and course.
- Offers Python, Java, Django, and SQL as course options.
- Displays a success message when the Register button is clicked.
- Includes a Selenium test for the successful registration flow.

## Project structure

```text
.
├── index.html
├── script.js
├── styles.css
└── tests/
    ├── conftest.py
    └── test_registration.py
```

## Run the application

Open `index.html` in a web browser. No web server is required.

## Run the automated test

Requirements:

- Python 3
- Google Chrome
- `pytest` and `selenium` Python packages

Install the test packages:

```bash
python -m pip install pytest selenium
```

Run the test from the project root:

```bash
python -m pytest
```

The test opens the local HTML file in Chrome, submits a sample registration, and checks the success message. Selenium Manager may download a compatible ChromeDriver the first time the test runs.
