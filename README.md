# CSP Sentinel – Content Security Policy Exploit Validator

## Overview

CSP Sentinel is a dynamic web security analysis tool that validates the real-world effectiveness of a website’s Content Security Policy (CSP).

Unlike traditional tools that only check for the presence or syntax of CSP headers, CSP Sentinel performs controlled browser-based exploit simulations to determine whether the policy actually blocks malicious script execution.

The system injects test payloads into a live browser session and observes runtime behavior to assess protection strength.


## Key Features

- Fetches and parses Content-Security-Policy headers
- Dynamically injects exploit payloads using Selenium
- Detects whether payloads are executed or blocked
- Performs nonce extraction and reuse analysis
- Calculates structured risk score with percentage
- Displays results through an interactive Streamlit dashboard
- Runs locally without external driver downloads


## Technology Stack

- Python 3.11+
- Streamlit
- Selenium
- ChromeDriver (manual setup)
- Requests


## How It Works

1. User enters a target URL.
2. The system fetches HTTP headers.
3. The CSP header is extracted and parsed.
4. Controlled attack payloads are generated.
5. A headless Chrome browser is launched.
6. Payloads are injected into the page.
7. The tool checks:
   - Whether the payload executed
   - Whether CSP blocked the payload
8. Nonce values are extracted and compared across multiple requests.
9. A risk score is calculated.
10. Results are displayed in the dashboard.


## Project Structure

csp_sentinel/
│
├── chromedriver.exe
├── streamlit_app.py
├── core/
│   ├── csp_fetcher.py
│   ├── csp_parser.py
│   ├── payloads.py
│   ├── exploit_tester.py
│   ├── nonce_analyzer.py
│   ├── risk_engine.py
│
└── venv/


## Installation Guide (Windows)

### 1. Clone or Download the Project

git clone <repository-url>
cd csp_sentinel

Or manually download and extract.


### 2. Create Virtual Environment

python -m venv venv

Activate:

venv\Scripts\activate


### 3. Install Dependencies

pip install streamlit selenium requests


### 4. Install ChromeDriver

1. Open Chrome:
   chrome://settings/help

2. Note your Chrome version.

3. Download matching ChromeDriver from:
   https://googlechromelabs.github.io/chrome-for-testing/

4. Extract chromedriver.exe.

5. Place it in the root project folder (same level as streamlit_app.py).


### 5. Run the Application

streamlit run streamlit_app.py

Open in browser:

http://localhost:8501


## Exploit Tests Performed

Currently implemented payload tests:

- Inline script injection simulation
- Event handler injection simulation
- Nonce reuse detection

Each exploit contributes weighted points to the overall risk score.


## Risk Scoring Model

- Each successful exploit execution: 3 points
- Nonce reuse detection: 2 points
- Dynamic maximum score calculation
- Risk percentage computation
- Risk classification:
  - Low Risk
  - Moderate Risk
  - High Risk

Example output:

Risk Score: 6 / 11
Risk Percentage: 54.55%
Risk Level: Moderate Risk


## Limitations

- Tests limited XSS payload types
- Single-page analysis
- Does not test advanced CSP bypass chains
- Requires local Chrome and ChromeDriver
- Not intended for unauthorized scanning


## Ethical Usage Notice

This tool is designed for:

- Academic research
- Security education
- Testing systems you own or have permission to test

Do not use this tool against unauthorized targets.


## Future Improvements

- Multi-page crawling support
- CSP directive weakness scoring
- Wildcard detection
- Report-only mode analysis
- PDF export
- Machine learning-based CSP misconfiguration detection
- Dockerized deployment


## Author

Developed as an advanced web security research project focusing on dynamic CSP validation and runtime exploit simulation.