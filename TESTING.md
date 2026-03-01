## TESTING info

### Testing Strategy

After using pytest for writing automated tests such cases are covered:
1) All four arithmetic operations (add, subtract, multiply, divide) with multiple input scenarios
2) Edge cases, such as division by zero, operations with large numbers, with decimals, negative numbers, and identity 
operations (when I multiply by 1 or subtract the same value)
3) Integration was tested, which means full calculator workflows combining multiple operations, clear and quit 
functionality, invalid input handling, and error messages
4) User input handling and error recovery mechanisms
5) Calculator state persistence across operations and state clearing

What was not tested:
- Non-functional requirements, such as performance, response time
- If menu display is accurate
- Behavior across different operating systems or Python versions

The testing strategy follows a white-box approach for unit tests. That's because I need to understand function 
implementation to test different cases. For integration tests I use a black-box approach because I am testing the system
as a user would without knowing internal implementation. 

I put more effort into fully testing arithmetic logic and error handling. I haven't tested non-functional aspects as 
they are not strictly required for this assignment.


### Lecture Concepts

**1. The Testing Pyramid**

My test suite follows the testing pyramid principles with the following proportions:
- **Unit Tests (24 out of 34):** they focus on individual functions (TestAdd, TestSubtract, TestMultiply, TestDivide, 
TestEdgeCases). They are fast and isolated and verify core logic without dependencies.
- **Integration Tests (10 out of 34):** they simulate end-to-end user workflows through the calculator interface, testing how components interact together.
- **System Tests (0 out of 34):** No tests were created as it was not obligatory
- **Acceptance Tests (0 out of 34):** No tests were created as it was not obligatory

This aligns with the pyramid's philosophy: the broader base of unit tests provides fast feedback on fundamental functionality, while a smaller set of integration tests validates that components work correctly together.

**2. Black-box and White-box Testing**

For *unit tests* I have used white-box approach. This is because for testing different cases and boundary conditions I 
need to have knowledge of function implementation. For example, `test_divide_by_zero` calls the divide function with 
zero to verify if it raises ZeroDivisionError. I know that the function checks if b is equal to 0, so I test this 
condition.

For *integration tests* I have used a black-box approach. This is because integration testing treats calculator as a 
complete system without knowing anything about internal implementation. I simulate user inputs, such as choices, 
numbers, quit command and verify that output matches expected behavior without caring about how the system achieves those 
results. These tests check that output contains expected operation results, not how they're computed.

**3. Functional vs Non-Functional Testing**

- **Functional Testing:** 
  - Correctness of arithmetic operations (add, subtract, multiply, divide)
  - Error handling (division by zero, invalid operations, invalid input)
  - Feature functionality (clear, quit, result persistence)
  - Data types and sizes (integers, floats, negative numbers, large numbers)
  
- **Non-Functional Testing:**
  - Performance testing (response time, calculation speed)
  - Usability testing (UI clarity, user experience)
  - Consistency across different OS and Python versions


I generally focused on functional testing, because it reflects the assignment requirements: checking that the calculator
performs arithmetic functions correctly and handles errors appropriately. That's why I have left checking non-functional
aspect

**4. Regression Testing Strategy**

My test suite is an effective regression testing foundation for future updates.
I have 34 passing tests covering unit and integration levels. So, future code changes can be validated against them. 
If someone modifies arithmetic logic or refactors the main loop, these tests will immediately catch any regressions. 

To run the tests I only need to execute `pytest test_main.py`. So running this single command after any code change 
ensures no existing functionality was broken. The comprehensive coverage of edge cases (large numbers, decimals, negative values) means subtle bugs in refactored code would likely be caught.

My tests can be added into a CI/CD pipeline to automatically run, preventing regressions from reaching production.

### Test Results Summary

| Test Name                                        | Type | Status |
|--------------------------------------------------|-|------|
| test_add_two_positive_integers                   | Unit | PASS |
| test_add_positive_and_negative                   | Unit | PASS |
| test_add_two_negative_numbers                    | Unit | PASS |
| test_add_decimals                                | Unit | PASS |
| test_add_zero                                    | Unit | PASS |
| test_subtract_smaller_from_larger                | Unit | PASS |
| test_subtract_larger_from_smaller                | Unit | PASS |
| test_subtract_negative_from_positive             | Unit | PASS |
| test_subtract_decimals                           | Unit | PASS |
| test_multiply_two_positive_integers              | Unit | PASS |
| test_multiply_by_zero                            | Unit | PASS |
| test_multiply_two_negative_numbers               | Unit | PASS |
| test_multiply_positive_and_negative              | Unit | PASS |
| test_multiply_decimals                           | Unit | PASS |
| test_divide_even_result                          | Unit | PASS |
| test_divide_decimal_result                       | Unit | PASS |
| test_divide_negative_result                      | Unit | PASS |
| test_divide_by_negative_divisor                  | Unit | PASS |
| test_divide_fraction_less_than_one               | Unit | PASS |
| test_divide_by_zero                              |  Unit | PASS |
| test_divide_zero_by_zero                         | Unit | PASS |
| test_operations_with_large_numbers               | Unit | PASS |
| test_subtract_same_value                         | Unit | PASS |
| test_multiply_by_one                             | Unit | PASS |
| test_addition_is_correct                         | Integration | PASS |
| test_clear_resets_is_working                     | Integration | PASS |
| test_several_operations_give_the_right_result    | Integration | PASS |
| test_division_by_zero_shows_error_message        | Integration | PASS |
| test_invalid_operation_shows_error               | Integration | PASS |
| test_subtraction_from_zero_gives_negative_number | Integration | PASS |
| test_clear_then_new_calculation                  | Integration | PASS |
| test_decimal_input                               | Integration | PASS |
| test_quit_exits_immediately                      | Integration | PASS |
| test_full_session_addition_then_division         | Integration | PASS |
