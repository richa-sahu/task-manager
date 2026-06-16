Feature: Tasks Page

  Background:
    Given I am logged in as "admin" with password "password123"

  @smoke
  Scenario: Tasks page loads after login
    Then the tasks page should be loaded
    And the welcome message should show "admin"

  @smoke
  Scenario: Add a single task
    When I add the task "Buy groceries"
    Then the task "Buy groceries" should be in the list
    And the task count should be 1

  @regression
  Scenario: Input is cleared after adding a task
    When I add the task "Read a book"
    Then the task input should be empty

  @regression
  Scenario: Add multiple tasks
    When I add the task "Task Alpha"
    And I add the task "Task Beta"
    And I add the task "Task Gamma"
    Then the task "Task Alpha" should be in the list
    And the task "Task Beta" should be in the list
    And the task "Task Gamma" should be in the list
    And the task count should be 3

  @regression
  Scenario: Add task using Enter key
    When I add the task "Enter key task" using the Enter key
    Then the task "Enter key task" should be in the list

  @regression
  Scenario: Empty submit shows validation error
    When I click the add button without entering text
    Then the task error message should be visible

  @smoke
  Scenario: Delete a task
    Given I have added the task "Task to delete"
    When I delete the task "Task to delete"
    Then the task "Task to delete" should not be in the list
    And the task count should be 0

  @regression
  Scenario: Delete one task leaves others intact
    Given I have added the task "First"
    And I have added the task "Middle"
    And I have added the task "Last"
    When I delete the task "Middle"
    Then the task "First" should be in the list
    And the task "Middle" should not be in the list
    And the task "Last" should be in the list
    And the task count should be 2

  @regression
  Scenario: Empty state visible when all tasks deleted
    Given I have added the task "Only task"
    When I delete the task "Only task"
    Then the empty state should be visible

  @regression
  Scenario: Mark task as done
    Given I have added the task "Finish report"
    When I mark "Finish report" as done
    Then the task "Finish report" should be marked as done
