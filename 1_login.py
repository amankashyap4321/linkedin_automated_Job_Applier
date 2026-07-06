from playwright.sync_api import sync_playwright
import time

def save_session():
    with sync_playwright() as p:
        # Open a visible browser window
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Navigate to LinkedIn
        page.goto("https://www.linkedin.com/login")
        print("!!! PLEASE LOG IN MANUALLY IN THE OPEN BROWSER WINDOW !!!")
        
        # Give yourself 60 seconds to type username, password, and any 2FA code
        time.sleep(60)
        
        # Save cookies and session state to a file
        context.storage_state(path="auth.json")
        print("Success! Your login session has been saved to auth.json")
        browser.close()

if __name__ == "__main__":
    save_session()