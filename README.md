# Python Skillgun Automation project

## 📌 Project Overview

This project is a web application automation framework developed using **Python, Selenium WebDriver, and Pytest**.

The framework automates different functionalities of the SkillGun student portal, including login, profile management, resume upload, placement drives, interview schedules, course materials, and other student activities.

The project follows the **Page Object Model (POM)** design pattern to maintain reusable, organized, and maintainable automation scripts.

## 🚀 Technologies Used

- **Programming Language:** Python
- **Automation Tool:** Selenium WebDriver
- **Testing Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Browser:** Google Chrome
- **Version Control:** Git and GitHub

## ✨ Features Automated

The following functionalities are covered by the automation scripts:

| No. | Module | Test Scenario |
|---|---|---|
| 1 | Login | Student login validation |
| 2 | New Placement Drive | Navigate to placement drives |
| 3 | Profile Settings | Access profile settings |
| 4 | Education Details | Edit education information |
| 5 | Contact Details | Update contact information |
| 6 | Resume Upload | Upload student resume |
| 7 | Interview Schedules | Access interview schedules |
| 8 | Applied Drives | View applied placement drives |
| 9 | Attended Drives | View attended drives |
| 10 | Course Material | Access course materials |
| 11 | Mock Interview | Access mock interview tips |
| 12 | Scheduled Drives | View scheduled drives |
| 13 | Refer a Friend | Access referral functionality |
| 14 | Model Resumes | Access model resumes |
| 15 | Self Introduction | Access self-introduction module |

## 📂 Project Structure

```text
AutomationProjectPOM1/
│
├── src/
│   └── pages/
│       ├── skillgunmain.py
│       ├── newplacementdriveapply.py
│       ├── profileset.py
│       ├── editeducationdetails.py
│       ├── editcontactdetails.py
│       ├── uploadresume.py
│       ├── interviewschedules.py
│       ├── applieddrives.py
│       ├── attendeddrives.py
│       ├── coursematerial.py
│       ├── mockinterview.py
│       ├── scheduledrives.py
│       ├── referfrnd.py
│       ├── modelresume.py
│       └── selfintroduction.py
│
├── test/
│   └── test_skillgun.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Chandu378/python_automation_project.git
```

### 2. Navigate to the Project Directory

```bash
cd python_automation_project
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .pf
```

### 4. Activate the Virtual Environment

For macOS/Linux:

```bash
source .pf/bin/activate
```

For Windows:

```bash
.pf\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install selenium pytest selenium-pagefactory
```

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

### 6. Browser Setup

Install Google Chrome and ensure that Selenium can access a compatible Chrome browser.

## ▶️ Execution Steps

Run the complete test suite:

```bash
python3 -m pytest -v -s test/test_skillgun.py
```

Run tests with a shorter output:

```bash
python3 -m pytest -v test/test_skillgun.py
```

Run a specific test:

```bash
python3 -m pytest -v -s test/test_skillgun.py::test_login
```

## 📊 Test Execution Results

The framework was successfully executed using Pytest.

**Latest recorded execution:**

- Total test cases: 15
- Passed: 15
- Failed: 0
- Testing framework: Pytest
- Browser: Google Chrome

```text
============================= test session starts =============================

collected 15 items

test_skillgun.py::test_login PASSED
test_skillgun.py::test_new_placement PASSED
test_skillgun.py::test_pro_set PASSED
test_skillgun.py::test_editeducation PASSED
test_skillgun.py::test_editcontact PASSED
test_skillgun.py::test_uploadresume PASSED
test_skillgun.py::test_intersche PASSED
test_skillgun.py::test_Apply PASSED
test_skillgun.py::test_attend PASSED
test_skillgun.py::test_course PASSED
test_skillgun.py::test_MI PASSED
test_skillgun.py::test_schedule PASSED
test_skillgun.py::test_refer PASSED
test_skillgun.py::test_modelres PASSED
test_skillgun.py::test_selfintro PASSED

============================= 15 passed =======================================
```

## 🏗️ Framework Architecture

### Page Object Model (POM)

This project uses the Page Object Model design pattern.

The framework separates page-related elements and actions into individual Python classes.

**Advantages:**

- Code reusability.
- Easy maintenance.
- Reduced code duplication.
- Better test organization.
- Improved readability.

### Pytest

Pytest is used to execute and manage the automation test cases.

The framework uses:
- Test functions.
- Assertions for validating page navigation.
- Verbose execution reports.
- Test execution through the command line.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python-based web automation.
- Selenium WebDriver.
- Pytest test execution.
- Page Object Model implementation.
- Browser interaction and navigation.
- Writing automated test cases.
- Git and GitHub version control.

## 👩‍💻 Author

**Chandana Bollini**

GitHub: https://github.com/Chandu378

---


