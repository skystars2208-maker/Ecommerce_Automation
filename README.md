# 🛒 E-Commerce Automation Testing Framework

## 📌 Project Overview

This project is an End-to-End Automation Testing Framework developed using **Python, Selenium WebDriver, Pytest, and Page Object Model (POM)**.

The framework automates the complete shopping flow of an E-Commerce website, starting from user registration to successful order placement.

---

## 🚀 Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- WebDriver Manager
- Pytest HTML Report

---

## ✅ Automated Test Scenarios

- User Registration
- User Login
- Homepage Verification
- Product Search
- Add Product to Cart
- Complete Checkout Process
  - Billing Address
  - Shipping Address
  - Shipping Method
  - Payment Method
  - Payment Information
  - Order Confirmation

---

## 📂 Project Structure

```text
Ecommerce_Automation/
│
├── pages/
│   ├── registration_page.py
│   ├── login_page.py
│   ├── search_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_registration.py
│   ├── test_login.py
│   ├── test_homepage.py
│   ├── test_search.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Project

### Clone the repository

```bash
git clone <repository-link>
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Execute all test cases

```bash
python -m pytest tests -v
```

### Generate HTML Report

```bash
python -m pytest tests -v --html=reports/report.html --self-contained-html
```

---

## 📊 Test Report

The project uses **pytest-html** to generate a detailed HTML execution report.

Example:

- Total Test Cases : 6
- Passed : 6
- Failed : 0

---

## ✨ Framework Features

- Page Object Model (POM)
- Reusable Page Classes
- Pytest Fixtures
- Explicit Waits
- Assertions
- HTML Reporting
- End-to-End Automation Flow

---

## 🔮 Future Enhancements

- Data Driven Testing
- Negative Test Scenarios
- Cross Browser Testing
- Jenkins CI/CD Integration
- Parallel Test Execution
- Logging Framework

---

## 👨‍💻 Author

Developed as a Selenium Automation Testing learning project using Python and Pytest.