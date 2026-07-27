# save_auth_state.py
from playwright.sync_api import sync_playwright
import time

def save_logged_in_state():
    with sync_playwright() as p:
        # Use Firefox (more reliable for MMT)
        browser = p.firefox.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) Gecko/20100101 Firefox/130.0",
            viewport={"width": 1280, "height": 720}
        )
        page = context.new_page()
        
        # Set a generous timeout
        page.set_default_timeout(60000)  # 60 seconds
        
        try:
            page.goto("https://www.makemytrip.com/", wait_until="networkidle")
        except Exception as e:
            print("First attempt failed, retrying with domcontentloaded...")
            page.goto("https://www.makemytrip.com/", wait_until="domcontentloaded")
        
        # Wait for the page to be interactive
        page.wait_for_selector("body", timeout=10000)
        
        # --- MANUAL LOGIN ---
        input("👉 Log in manually in the browser window, then press ENTER here...")
        
        # Save the session
        context.storage_state(path="auth.json")
        print("✅ Session saved to auth.json! You can close the browser.")
        
        # Wait a moment before closing
        time.sleep(2)
        browser.close()

if __name__ == "__main__":
    save_logged_in_state()