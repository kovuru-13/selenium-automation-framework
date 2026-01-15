🚀 Selenium Automation Framework (Python)
📌 Project Overview

This project is a Selenium Automation Testing Framework built using Python and pytest to automate a web-based registration application.

The framework is designed following industry best practices such as Page Object Model (POM), data-driven testing, and parallel execution, making it scalable, maintainable, and reliable.

🛠️ Tech Stack

Language: Python

Automation Tool: Selenium WebDriver

Test Framework: pytest

Design Pattern: Page Object Model (POM)

Reporting: pytest-html

Parallel Execution: pytest-xdist

📂 Project Structure
selenium_automation
│
├── pages
│   ├── __init__.py
│   └── registration_page.py
│
├── tests
│   ├── __init__.py
│   ├── conftest.py
│   └── test_registration.py
│
├── reports
│   └── report.html
│
├── profile.jpg
└── requirements.txt

✨ Key Features
✅ Page Object Model (POM)

Separates page logic from test logic

Improves code readability and maintainability

✅ pytest Framework

Easy test execution and assertions

Supports fixtures, parameterization, and plugins

✅ conftest.py (Fixtures)

Centralized browser setup and teardown

Avoids duplicate code in test cases

✅ Parameterization (Data-Driven Testing)

Runs the same test with multiple input values

Used for testing invalid email and mobile numbers

✅ Positive & Negative Test Cases

Valid registration scenario

Invalid email formats

Invalid mobile numbers

Missing mandatory fields

✅ Parallel Execution

Tests run in parallel using pytest-xdist

Reduces overall execution time

✅ Flaky Test Handling

Explicit waits

Page load validation

Retry logic for unstable environments

✅ HTML Reporting

Detailed HTML test reports

Shows test status, execution time, and environment details

🌐 Application Under Test

URL: https://demoqa.com/automation-practice-form

Type: Student Registration Form

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/your-username/selenium-automation-framework.git
cd selenium-automation-framework

2️⃣ Install Dependencies
pip install -r requirements.txt

▶️ How to Run Tests
🔹 Run Tests Normally
pytest

🔹 Run Tests with HTML Report
pytest --html=reports/report.html

🔹 Run Tests in Parallel (Recommended)
pytest -n 2 --html=reports/report.html

📊 Test Report

After execution, open the HTML report:

reports/report.html


The report contains:

Test case status (Pass/Fail)

Execution time

Environment details

🧠 What I Learned from This Project

Building a Selenium automation framework from scratch

Applying Page Object Model design pattern

Handling flaky tests in parallel execution

Writing data-driven and negative test cases

Generating professional HTML test reports

🎯 Future Enhancements

Screenshot capture on test failure

CI/CD integration (Jenkins / GitHub Actions)

Cross-browser testing

Retry mechanism for failed tests

👤 Author

Lakshmaiah Kovuru
B.Tech – Computer Science & Engineering
Aspiring Automation Test Engineer
