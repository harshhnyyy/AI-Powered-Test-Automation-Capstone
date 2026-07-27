# persistent_login.py
from playwright.sync_api import sync_playwright
import os

# This folder will store your Chrome profile (cookies, local storage, etc.)
PROFILE_DIR = os.path.join(os.getcwd(), "chrome_profile")

def setup_persistent_profile():
    with sync_playwright() as p:
        # Launch persistent context (this uses your real Chrome profile)
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled",  # hide automation
                "--disable-features=IsolateOrigins,site-per-process",
                "--disable-web-security",
                "--disable-features=BlockInsecurePrivateNetworkRequests",
            ],
            viewport={"width": 1280, "height": 720},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        # Navigate to MakeMyTrip
        page.goto("https://www.makemytrip.com/", wait_until="domcontentloaded")
        
        print("🔓 Log in manually in the browser window.")
        input("👉 After logging in, press ENTER here to save the profile...")
        
        # The profile is automatically saved when context closes.
        context.close()
        print("✅ Profile saved. You can now run your tests.")

if __name__ == "__main__":
    setup_persistent_profile()