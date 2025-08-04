Selenium Login Automation with Python
Project Purpose
This project demonstrates automated UI testing of a login page using Selenium WebDriver, pytest, and the Page Object Model (POM) pattern. It validates both successful and failed login scenarios on the sample site:
https://practicetestautomation.com/practice-test-login/

Project Structure
text
.
├── pages/
│   ├── base_page.py      # Contains BasePage class with shared page methods
│   └── login_page.py     # LoginPage class with login page elements and actions
├── tests/
│   └── test_login.py     # Test cases for login scenarios
├── venv/                 # Python virtual environment folder (local to your machine)
├── requirements.txt      # Python dependencies
└── README.md             # Project overview and setup instructions

Key Features
Uses Page Object Model (POM) to separate page logic from test logic
Utilizes pytest for test execution and fixtures
Automates browser interaction with Selenium WebDriver
Automatically manages ChromeDriver with chromedriver_autoinstaller

Setup Instructions
Create and activate a virtual environment:
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

Install dependencies:pip install -r requirements.txt
Run the tests:pytest tests/
Test Scenarios Covered
Valid Login: Confirms login success with valid credentials
Invalid Login: Confirms appropriate error message when login fails