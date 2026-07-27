# chatbot/chatbot.py
import os

class TestingAssistant:
    def __init__(self):
        self.rtm_content = self.load_file("requirements/planning/rtm.txt")
        self.test_plan = self.load_file("requirements/planning/test_plan.txt")
        self.requirements = self.load_file("requirements/flight_requirements.txt")
        self.test_cases = self.load_file("test_data/test_cases.csv")

    def load_file(self, path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"[File not found: {path}]"

    def ask(self, question):
        q = question.lower()

        if "test cases" in q or "scenario" in q:
            return f"Here are the test cases (first 500 chars):\n{self.test_cases[:500]}..."

        elif "playwright" in q or "code" in q:
            return """Here's a sample Playwright code:
```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://www.makemytrip.com")
    page.fill("input[placeholder='From']", "Delhi")
    page.fill("input[placeholder='To']", "Mumbai")
    page.click("button:has-text('Search')")
    browser.close()
```"""

        elif "rtm" in q:
            return f"RTM summary:\n{self.rtm_content[:800]}..."

        elif "plan" in q:
            return f"Test Plan summary:\n{self.test_plan[:500]}..."

        else:
            return "I can help with: test cases, Playwright code, RTM, or test plan. What would you like?"

if __name__ == "__main__":
    bot = TestingAssistant()
    print("🤖 AI Testing Assistant (type 'exit' to quit)")
    while True:
        q = input("\nAsk me: ")
        if q.lower() in ['exit', 'quit']:
            break
        print(f"\nBot: {bot.ask(q)}")