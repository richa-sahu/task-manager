*** Settings ***
Library     SeleniumLibrary
Resource    variables.resource


*** Keywords ***
Tasks Page Should Be Loaded
    [Documentation]    Confirm we are on the tasks page and welcome bar is visible
    Wait Until Location Contains    tasks.html    timeout=${TIMEOUT}
    Element Should Be Visible       ${LOGOUT_BTN}

Welcome Message Should Show
    [Arguments]    ${username}
    ${text}=    Get Text    ${USERNAME_DISPLAY}
    Should Be Equal    ${text}    ${username}

Add Task
    [Arguments]    ${task_text}
    Clear Element Text    ${TASK_INPUT}
    Input Text            ${TASK_INPUT}    ${task_text}
    Click Button          ${ADD_BTN}

Add Task Via Enter Key
    [Arguments]    ${task_text}
    Clear Element Text    ${TASK_INPUT}
    Input Text            ${TASK_INPUT}    ${task_text}
    Press Keys            ${TASK_INPUT}    RETURN

Delete Task
    [Arguments]    ${task_text}
    ${delete_btn}=    Set Variable
    ...    xpath://span[@class='task-text'][normalize-space()='${task_text}']/../button[@class='delete-btn']
    Wait Until Element Is Visible    ${delete_btn}    timeout=${TIMEOUT}
    Click Element    ${delete_btn}

Toggle Task Done
    [Arguments]    ${task_text}
    ${checkbox}=    Set Variable
    ...    xpath://span[@class='task-text'][normalize-space()='${task_text}']/../input[@type='checkbox']
    Click Element    ${checkbox}

Task Should Be In List
    [Arguments]    ${task_text}
    ${locator}=    Set Variable
    ...    xpath://span[@class='task-text'][normalize-space()='${task_text}']
    Wait Until Element Is Visible    ${locator}    timeout=${TIMEOUT}

Task Should Not Be In List
    [Arguments]    ${task_text}
    ${locator}=    Set Variable
    ...    xpath://span[@class='task-text'][normalize-space()='${task_text}']
    Wait Until Element Is Not Visible    ${locator}    timeout=${SHORT_TIMEOUT}

Task Count Should Be
    [Arguments]    ${expected}
    ${actual}=    Get Text    ${TASK_COUNT}
    Should Be Equal As Integers    ${actual}    ${expected}

Task Should Be Marked Done
    [Arguments]    ${task_text}
    ${row}=       Set Variable
    ...    xpath://span[@class='task-text'][normalize-space()='${task_text}']/..
    ${classes}=   Get Element Attribute    ${row}    class
    Should Contain    ${classes}    done

Input Should Be Empty
    ${value}=    Get Value    ${TASK_INPUT}
    Should Be Empty    ${value}

Empty State Should Be Visible
    Element Should Be Visible    ${EMPTY_STATE}

Task Error Should Be Visible
    Element Should Be Visible    ${ERROR_MSG}

Click Logout
    Click Button    ${LOGOUT_BTN}
    Wait Until Location Contains    login.html    timeout=${TIMEOUT}
