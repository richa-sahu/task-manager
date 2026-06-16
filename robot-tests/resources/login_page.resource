*** Settings ***
Library     SeleniumLibrary
Resource    variables.resource


*** Keywords ***
Navigate To Login Page
    [Documentation]    Open the login page and wait for it to be ready
    Delete All Cookies
    Go To    ${LOGIN_URL}
    Wait Until Element Is Visible    ${LOGIN_BTN}    timeout=${TIMEOUT}

Enter Username
    [Arguments]    ${username}
    Clear Element Text    ${USERNAME_INPUT}
    Input Text    ${USERNAME_INPUT}    ${username}

Enter Password
    [Arguments]    ${password}
    Clear Element Text    ${PASSWORD_INPUT}
    Input Text    ${PASSWORD_INPUT}    ${password}

Click Sign In
    Click Button    ${LOGIN_BTN}

Login With Credentials
    [Documentation]    Full login action — type username, password, click Sign In
    [Arguments]    ${username}    ${password}
    Enter Username    ${username}
    Enter Password    ${password}
    Click Sign In

Login Should Succeed
    [Documentation]    Assert redirect to tasks page happened
    Wait Until Location Contains    tasks.html    timeout=${TIMEOUT}
    Element Should Be Visible    ${LOGOUT_BTN}

Login Should Fail With Message
    [Arguments]    ${expected_message}
    Element Should Be Visible    ${LOGIN_ERROR}
    Element Text Should Be       ${LOGIN_ERROR}    ${expected_message}

Login Error Should Not Be Visible
    Element Should Not Be Visible    ${LOGIN_ERROR}

Logout If On Tasks Page
    [Documentation]    If we ended up on tasks page, log out so next test gets a clean login page
    ${current_url}=    Get Location
    ${on_tasks}=       Run Keyword And Return Status    Should Contain    ${current_url}    tasks.html
    Run Keyword If     ${on_tasks}    Click Logout      
