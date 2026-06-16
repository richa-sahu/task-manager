*** Settings ***
Library     SeleniumLibrary
Library     Process
Resource    variables.resource


*** Keywords ***
Open Browser With Webdriver Manager
    [Documentation]    Launch Chrome using webdriver-manager for automatic driver handling
    ${service}=    Evaluate
    ...    __import__('selenium.webdriver.chrome.service', fromlist=['Service']).Service(__import__('webdriver_manager.chrome', fromlist=['ChromeDriverManager']).ChromeDriverManager().install())
    ...    modules=selenium.webdriver.chrome.service, webdriver_manager.chrome
    ${options}=    Evaluate    __import__('selenium.webdriver', fromlist=['ChromeOptions']).ChromeOptions()    modules=selenium.webdriver
    Call Method    ${options}    add_argument    --no-sandbox
    Call Method    ${options}    add_argument    --disable-dev-shm-usage
    Create Webdriver    Chrome    options=${options}    service=${service}
    Set Window Size    1400    900

Close Browser Safely
    Run Keyword And Ignore Error    Close All Browsers
