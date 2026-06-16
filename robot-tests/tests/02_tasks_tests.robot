*** Settings ***
Documentation       Tasks page tests — covers add, delete, validation,
...                 checkbox, and edge cases. Requires login first.

Library             SeleniumLibrary
Resource            ../resources/variables.resource
Resource            ../resources/browser_setup.resource
Resource            ../resources/login_page.resource
Resource            ../resources/tasks_page.resource

Suite Setup         Run Keywords
...                 Open Browser With Webdriver Manager    AND
...                 Navigate To Login Page                 AND
...                 Login With Credentials    admin    password123    AND
...                 Login Should Succeed
Suite Teardown      Close Browser Safely
Test Setup          Reload Page


*** Test Cases ***

TC01 Tasks Page Loads After Login
    [Tags]    smoke
    Tasks Page Should Be Loaded
    Welcome Message Should Show    admin

TC02 Add A Single Task
    [Tags]    smoke
    Add Task    Buy groceries
    Task Should Be In List    Buy groceries
    Task Count Should Be    1

TC03 Input Is Cleared After Adding Task
    [Tags]    regression
    Add Task    Read a book
    Input Should Be Empty

TC04 Add Multiple Tasks
    [Tags]    regression
    Add Task    Task Alpha
    Add Task    Task Beta
    Add Task    Task Gamma
    Task Should Be In List    Task Alpha
    Task Should Be In List    Task Beta
    Task Should Be In List    Task Gamma
    Task Count Should Be    3

TC05 Add Task Via Enter Key
    [Tags]    regression
    Add Task Via Enter Key    Enter key task
    Task Should Be In List    Enter key task

TC06 Empty Submit Shows Validation Error
    [Tags]    regression    validation
    Click Button    ${ADD_BTN}
    Task Error Should Be Visible

TC07 Delete A Task
    [Tags]    smoke
    Add Task    Task to delete
    Delete Task    Task to delete
    Task Should Not Be In List    Task to delete
    Task Count Should Be    0

TC08 Delete One Task Leaves Others
    [Tags]    regression
    Add Task    First
    Add Task    Middle
    Add Task    Last
    Delete Task    Middle
    Task Should Be In List      First
    Task Should Not Be In List  Middle
    Task Should Be In List      Last
    Task Count Should Be    2

TC09 Empty State Visible When All Tasks Deleted
    [Tags]    regression
    Add Task    Only task
    Delete Task    Only task
    Empty State Should Be Visible

TC10 Mark Task As Done
    [Tags]    regression
    Add Task    Finish report
    Toggle Task Done    Finish report
    Task Should Be Marked Done    Finish report
