# Python OOP – Bank Accounts

## Overview

This repository contains my Python Object-Oriented Programming (OOP) internship module. It focuses on understanding core OOP principles and applying them through practical Python exercises.

The module explores how to design reusable, maintainable, and modular Python applications using classes, inheritance, abstraction, polymorphism, decorators, and exception handling.

## Concepts Covered

- **Classes and Objects:** Constructors, `self`, instance and class attributes.
- **Encapsulation:** Properties, getters, setters, and controlled access to attributes.
- **Inheritance:** Parent and child classes, method overriding, and `super()`.
- **Polymorphism:** Common interfaces and duck typing.
- **Abstraction:** Abstract base classes and abstract methods.
- **Dunder Methods:** Special methods such as `__str__`, `__repr__`, and `__len__`.
- **Decorators:** Function decorators, timer and retry decorators.
- **Context Managers:** Managing resources and file operations.
- **Exception Handling:** Custom exceptions and error handling.
- **Testing:** Writing unit tests using pytest.
- **SOLID Principles:** Introduction to writing maintainable and extensible code.

## Practical Exercises

### 1. Bank Account Management
- Created a base `Account` class with `Savings` and `Current` account subclasses.
- Practised inheritance and method overriding.
- Implemented account withdrawal rules and custom exceptions.

### 2. Notification System
- Designed a `Notifier` abstraction.
- Explored Email, SMS, and Console notification implementations.
- Practised factory-based object creation.

### 3. Decorators and Context Managers
- Practised timer and retry decorators.
- Implemented a context manager for logging file operations.
- Used tests to verify functionality.

## Project Structure

```text
bank_accounts/
│
├── main.py
├── notifier.py
├── student_report.py
├── student_report.txt
├── test_student_report.py
└── .gitignore
```

## Technologies Used

- Python
- Object-Oriented Programming
- pytest
- Git and GitHub

## Learning Objective

The objective of this module is to build a strong foundation in Python OOP and understand how object-oriented design helps create reusable, testable, and maintainable applications.

---

*Part of my AI/ML internship learning journey.*
