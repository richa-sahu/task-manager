# Task Manager — E2E Automation Framework

A complete end-to-end automation project demonstrating three industry-standard
test frameworks targeting the same web application, deployed on Kubernetes.

![Smoke Tests](https://github.com/richa-sahu/task-manager/actions/workflows/smoke-tests.yml/badge.svg)

---

## What this project demonstrates

- Building and containerising a multi-page web app with Docker
- Deploying to a local Kubernetes cluster (kind)
- Page Object Model (POM) design across three frameworks
- Keyword-driven testing with Robot Framework
- BDD testing with Cucumber (pytest-bdd + Gherkin)
- Modern browser automation with Playwright
- CI/CD pipeline with GitHub Actions (kind cluster + all three suites)
- Allure and pytest-html reporting

---

## Project Structure

```
task-manager/
├── .github/
│   └── workflows/
│       └── smoke-tests.yml       ← GitHub Actions CI pipeline
├── app/
│   ├── index.html                ← Redirect to login
│   ├── login.html                ← Login page (page 1)
│   └── tasks.html                ← Task manager (page 2)
├── k8s/
│   ├── deployment.yaml           ← Kubernetes Deployment (2 replicas)
│   └── service.yaml              ← NodePort Service (port 30080)
├── robot-tests/
│   ├── resources/
│   │   ├── variables.resource    ← All locators and config
│   │   ├── browser_setup.resource
│   │   ├── login_page.resource   ← Login POM (keywords)
│   │   └── tasks_page.resource   ← Tasks POM (keywords)
│   ├── tests/
│   │   ├── 01_login_tests.robot  ← 10 login tests
│   │   └── 02_tasks_tests.robot  ← 10 task tests
│   └── requirements.txt
├── cucumber-tests/
│   ├── pages/
│   │   ├── base_page.py          ← BasePage with Selenium helpers
│   │   ├── login_page.py         ← Login POM
│   │   └── tasks_page.py         ← Tasks POM
│   ├── features/
│   │   ├── login.feature         ← Gherkin scenarios
│   │   └── tasks.feature
│   ├── tests/
│   │   ├── conftest.py           ← Fixtures + session management
│   │   ├── test_login.py         ← Step definitions
│   │   └── test_tasks.py
│   └── requirements.txt
├── playwright-tests/
│   ├── pages/
│   │   ├── base_page.py          ← BasePage with Playwright API
│   │   ├── login_page.py         ← Login POM
│   │   └── tasks_page.py         ← Tasks POM
│   ├── tests/
│   │   ├── conftest.py           ← Browser/page fixtures
│   │   ├── test_login.py
│   │   └── test_tasks.py
│   └── requirements.txt
├── Dockerfile
└── README.md
```

---

## The App

Two-page web application:

| Page | URL | Description |
|---|---|---|
| Login | `/login.html` | Username + password form |
| Tasks | `/tasks.html` | Add, delete, complete tasks |

Valid credentials: `admin / password123` · `user / test1234`

---

## Local Setup

### Prerequisites
- Docker
- kind (`brew install kind`)
- kubectl (`brew install kubectl`)
- Python 3.12+

### 1. Clone the repo
```bash
git clone https://github.com/richa-sahu/task-manager.git
cd task-manager
```

### 2. Build and deploy
```bash
# Build Docker image
docker build -t task-manager:v1 .

# Create kind cluster
kind create cluster --name task-manager

# Load image into kind
kind load docker-image task-manager:v1 --name task-manager

# Deploy
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# Verify
kubectl get pods
kubectl get service task-manager

# Access the app
kubectl port-forward service/task-manager 8080:80
# Open http://localhost:8080
```

### 3. Run Robot Framework tests
```bash
cd robot-tests
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# All tests
robot --outputdir results tests/

# Smoke only
robot --outputdir results --include smoke tests/

# Open report
open results/report.html
```

### 4. Run Cucumber tests
```bash
cd cucumber-tests
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# All tests
pytest tests/ -v

# Smoke only
pytest tests/ -v -m smoke

# With Allure
pytest tests/ -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

### 5. Run Playwright tests
```bash
cd playwright-tests
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# All tests
pytest tests/ -v

# Smoke only
pytest tests/ -v -m smoke

# Headed (watch the browser)
pytest tests/ -v --headed

# With Allure
pytest tests/ -v --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## CI/CD Pipeline

The GitHub Actions pipeline runs on every push to `main` or PR.

### What it does

```
push / PR
    │
    ├── robot-smoke ──────┐
    ├── cucumber-smoke ───┼──→ summary (pass/fail)
    └── playwright-smoke ─┘
```

Each job independently:
1. Spins up a kind cluster on the GitHub Actions runner
2. Builds the Docker image
3. Loads it into kind
4. Deploys via kubectl
5. Runs smoke tests against `http://localhost:30080`
6. Uploads HTML + Allure results as artifacts

All three jobs run in parallel — total CI time is roughly the slowest single suite.

### Artifacts

After each run, download from the Actions tab:
- `robot-results/` — `report.html`, `log.html`
- `cucumber-results/` — `report.html`, `allure-results/`
- `playwright-results/` — `report.html`, `allure-results/`

---

## Framework Comparison

| | Robot Framework | Cucumber | Playwright |
|---|---|---|---|
| Language | .robot DSL | Gherkin + Python | Python |
| POM style | Resource keywords | Python classes | Python classes |
| Waits | Manual (timeout args) | Manual (WebDriverWait) | Auto-wait built in |
| Speed | Slowest | Slow | Fastest |
| BDD/Gherkin | Not native | Native | Not native |
| Multi-browser | Via Selenium | Via Selenium | Chromium, Firefox, WebKit |
| Best for | Non-dev teams | BDD with stakeholders | Modern CI pipelines |

---

## Test Coverage

| Scenario | Robot | Cucumber | Playwright |
|---|---|---|---|
| Page loads correctly | ✓ smoke | ✓ smoke | ✓ smoke |
| Valid login redirects | ✓ smoke | ✓ smoke | ✓ smoke |
| Welcome message shows username | ✓ smoke | ✓ smoke | ✓ smoke |
| Wrong credentials shows error | ✓ regression | ✓ regression | — |
| Empty fields validation | ✓ regression | ✓ regression | — |
| Logout returns to login | ✓ regression | ✓ regression | — |
| Add a single task | ✓ smoke | ✓ smoke | ✓ smoke |
| Task count increments | ✓ regression | ✓ regression | — |
| Input cleared after add | ✓ regression | ✓ regression | — |
| Add multiple tasks | ✓ regression | ✓ regression | — |
| Add via Enter key | ✓ regression | ✓ regression | — |
| Delete a task | ✓ smoke | ✓ smoke | ✓ smoke |
| Empty state after all deleted | ✓ regression | ✓ regression | — |
| Mark task as done | ✓ regression | ✓ regression | — |

---

## Tech Stack

| Layer | Technology |
|---|---|
| App | HTML + JavaScript (vanilla) |
| Web server | nginx:alpine |
| Container | Docker |
| Orchestration | Kubernetes (kind locally, GitHub Actions in CI) |
| Framework 1 | Robot Framework 7 + SeleniumLibrary |
| Framework 2 | pytest-bdd + Selenium WebDriver |
| Framework 3 | Playwright (pytest-playwright) |
| Reporting | Robot HTML reports · pytest-html · Allure |
| CI/CD | GitHub Actions |