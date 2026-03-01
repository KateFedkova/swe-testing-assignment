# swe-testing-assignment

### Project Description

Quick-Calc is a basic command-line calculator written in Python. It provides a functionality to add, subtract, multiply 
and divide numbers, as well as reset current result to zero. It maintains a running result across operations

### Setup Instructions

For running the application without tests (another option is discussed below) you need to execute this command:
```bash
python main.py
```

After this start following instructions which you will see in the command line.

### How to Run Tests

Before running tests make sure to install **pytest** framework with this command:

```bash
pip install pytest
```

After installing the framework, run the tests with this command:

```bash
pytest test_main.py -v
```

The `-v` flag prints each test name and its status. If you don't want to see this extra information use this command 
instead:

```bash
pytest test_main.py
```

### Testing Framework Research

In Python the most popular testing frameworks are Pytest and Unittest.

**Unittest pros**:
1) Unittest is a built-in testing framework. So, there is no need to install it separately. 
2) Unittest has a collection of classes and functions for writing test cases. Also, it has a variety of assertion 
methods. 
3) The unittest test runner can find and run tests by itself, which means we don't need to run each and every test by 
ourselves.
4) Unittest provides an opportunity to group tests by logic. For example, one test function for one "ordinary" function. 
As a result, if one test fails, others won't be affected (test isolation)
5) Unittest can be used to create integration, and unit tests, and more.


**Unittest cons**:
1) Unittest has repetitive and verbose syntax which can be difficult for a beginner to understand and read.
2) It doesn't have a lot of built-in capabilities. If you need to create a more complex testing case, you will highly 
likely need to use third-party libraries.


**Pytest pros**:
1) Pytest has more readable syntax compared to unittest. Therefore, it's easier to write tests. 
2) Pytest can be used to create unit and integration tests. 
3) It provides test reports with information about test durations, failures, and errors, which helps in debugging
4) Pytest can find and run tests by itself, which means we don't need to run each and every test by ourselves.
5) Pytest has fixture mechanism, which enables the setup of test environments, data, and dependencies, 
which can be useful for complex test cases.
6) There are a lot of third-party plugins, which improve functionality of pytest


**Pytest cons**:
1) As there are lots of features, it might be hard for a beginner to learn all of them at once
2) Fixtures and parameterization depend on third-party libraries, which introduce new dependencies 
that should be taken into consideration.


As pytest definitely has more advantages than unittest, I have chosen this option. Moreover, I am new to writing automated 
tests and the fact that pytest has simpler syntax then unittest means that this option is more suitable for me a beginner.
