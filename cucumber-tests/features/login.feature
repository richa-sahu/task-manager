Feature: Login Page

  Background:
    Given I am on the login page

  @smoke
  Scenario: Login page loads correctly
    Then the page title should be "Login — Task Manager"
    And the username field should be visible
    And the password field should be visible

  @smoke
  Scenario: Valid login with admin redirects to tasks page
    When I login with username "admin" and password "password123"
    Then I should be redirected to the tasks page

  @smoke
  Scenario: Welcome message shows logged in username
    When I login with username "admin" and password "password123"
    Then the welcome message should show "admin"

  @regression
  Scenario: Second valid user can login
    When I login with username "user" and password "test1234"
    Then I should be redirected to the tasks page
    And the welcome message should show "user"

  @regression
  Scenario: Wrong password shows error
    When I login with username "admin" and password "wrongpassword"
    Then the error message should be "Invalid username or password. Please try again."

  @regression
  Scenario: Wrong username shows error
    When I login with username "unknown" and password "password123"
    Then the error message should be "Invalid username or password. Please try again."

  @regression
  Scenario: Empty username shows error
    When I enter password "password123"
    And I click sign in
    Then the error message should be "Please enter your username."

  @regression
  Scenario: Empty password shows error
    When I enter username "admin"
    And I click sign in
    Then the error message should be "Please enter your password."

  @regression
  Scenario: Both fields empty shows error
    When I click sign in
    Then the error message should be "Please enter your username and password."

  @regression
  Scenario: Logout returns to login page
    When I login with username "admin" and password "password123"
    Then I should be redirected to the tasks page
    When I click logout
    Then the page title should be "Login — Task Manager"
