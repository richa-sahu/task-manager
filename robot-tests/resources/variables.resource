*** Variables ***
# Override from CLI: --variable BASE_URL:http://localhost:30080
${BASE_URL}         http://localhost:8080
${LOGIN_URL}        ${BASE_URL}/login.html
${TASKS_URL}        ${BASE_URL}/tasks.html
${BROWSER}          chrome
${TIMEOUT}          10s
${SHORT_TIMEOUT}    3s

# Login page
${USERNAME_INPUT}      id:username
${PASSWORD_INPUT}      id:password
${LOGIN_BTN}           id:login-btn
${LOGIN_ERROR}         id:error-msg

# Tasks page
${TASK_INPUT}          id:task-input
${ADD_BTN}             id:add-btn
${TASK_COUNT}          id:task-count
${TASK_LIST}           id:task-list
${ERROR_MSG}           id:error-msg
${EMPTY_STATE}         id:empty-state
${LOGOUT_BTN}          id:logout-btn
${USERNAME_DISPLAY}    id:username-display