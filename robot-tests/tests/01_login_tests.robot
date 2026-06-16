*** Settings ***
Documentation       Login page tests — covers valid login, invalid credentials,
...                 validation errors, and logout flow.

Library             SeleniumLibrary
Resource            ../resources/variables.resource
Resource            ../resources/browser_setup.resource
Resource            ../resources/login_page.resource
Resource            ../resources/tasks_page.resource

Suite Setup         Open Browser With Webdriver Manager
Suite Teardown      Close Browser Safely
Test Setup          Navigate To Login Page
Test Teardown       Logout If On Tasks Page


*** Test Cases ***

TC01 Login Page Loads Correctly
    [Tags]    smoke
    Title Should Be         Login — Task Manager
    Element Should Be Visible    ${USERNAME_INPUT}
    Element Should Be Visible    ${PASSWORD_INPUT}
    Element Should Be Visible    ${LOGIN_BTN}

TC02 Valid Login Redirects To Tasks Page
    [Tags]    smoke
    Login With Credentials    admin    password123
    Login Should Succeed

TC03 Welcome Message Shows Logged In Username
    [Tags]    smoke
    Login With Credentials    admin    password123
    Login Should Succeed
    Welcome Message Should Show    admin

TC04 Second Valid User Can Login
    [Tags]    regression
    Login With Credentials    user    test1234
    Login Should Succeed
    Welcome Message Should Show    user

TC05 Wrong Password Shows Error
    [Tags]    regression
    Login With Credentials    admin    wrongpassword
    Login Should Fail With Message    Invalid username or password. Please try again.

TC06 Wrong Username Shows Error
    [Tags]    regression
    Login With Credentials    unknown    password123
    Login Should Fail With Message    Invalid username or password. Please try again.

TC07 Empty Username Shows Error
    [Tags]    regression    validation
    Enter Password    password123
    Click Sign In
    Login Should Fail With Message    Please enter your username.

TC08 Empty Password Shows Error
    [Tags]    regression    validation
    Enter Username    admin
    Click Sign In
    Login Should Fail With Message    Please enter your password.

TC09 Both Fields Empty Shows Error
    [Tags]    regression    validation
    Click Sign In
    Login Should Fail With Message    Please enter your username and password.

TC10 Logout Returns To Login Page
    [Tags]    regression
    Login With Credentials    admin    password123
    Login Should Succeed
    Click Logout
    Title Should Be    Login — Task Manager
