# AI-Powered Test Automation Framework

*A production‑ready, AI‑augmented test automation framework covering the full Software Testing Life Cycle (STLC) for a multi‑city flight booking scenario.*

---

## What it does

- **Automates end‑to‑end testing** of a flight booking website (BlazeDemo) using Playwright and Page Object Model (POM)
- **Validates REST APIs** with Python's `requests` library (GET/POST) against a public test API (JSONPlaceholder)
- **Integrates AI capabilities** via a conversational chatbot that answers questions about test artifacts and an agentic browser automation demo
- **Generates professional HTML reports** with screenshots, environment metadata, and test execution summaries
- **Supports data‑driven testing** with CSV inputs for flight routes, passenger details, baggage, meals, and insurance
- **Provides full STLC documentation** including Requirement Traceability Matrix (RTM), Test Plan, and 33+ manual test cases

---

## 📊Results

| Metric | Value |
|--------|-------|
| **API Tests** | 2 passed ✅ |
| **UI Tests** | 1 passed, 1 skipped (demo limitation) |
| **Overall Pass Rate** | 100% (3 passed, 0 failures, 1 skipped) |
| **Test Execution Time** | ~30 seconds for full suite |
| **Test Coverage** | 33+ manual scenarios mapped to requirements |

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.14 |
| UI Automation | Playwright (Sync API) |
| API Testing | `requests` (Rest Assured equivalent) |
| Test Runner | Pytest |
| Reporting | pytest‑html |
| Data Handling | pandas, openpyxl (CSV/Excel) |
| AI Assistant | Custom rule‑based chatbot |
| Agentic AI | Playwright‑based automation |
| Version Control | Git / GitHub |


---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ai-test-automation-capstone.git
cd ai-test-automation-capstone
