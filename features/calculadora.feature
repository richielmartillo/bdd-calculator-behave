

  Feature: Calculator

  Scenario: Sum of two numbers
    Given I have the numbers 2 and 3
    When I add the numbers
    Then the result should be 5


    Scenario: Sum of several numbers (table)
  When I add the following numbers:
    | number |
    | 1      |
    | 2      |
    | 3      |
    | 4      |
    | 5      |
  Then the result should be 15

