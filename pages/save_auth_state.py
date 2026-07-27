# save_auth_state.py
from playwright.sync_api import sync_playwright

def save_logged_in_state():
    with sync_playwright() as p:
        # Launch browser in non-headless mode so YOU can log in
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Go to MakeMyTrip
        page.goto("https://www.makemytrip.com/")
        
        # --- PAUSE HERE ---
        # YOU will manually click "Login/Signup" and log in with your email/password or Google.
        # YOU will also dismiss any popups.
        input("👉 Log in manually in the browser window, then press ENTER here...")
        
        # After you press ENTER, the script saves the session.
        context.storage_state(path="auth.json")  # Saves cookies + localStorage
        print("✅ Session saved to auth.json! You can close the browser.")
        browser.close()

if __name__ == "__main__":
    save_logged_in_state()