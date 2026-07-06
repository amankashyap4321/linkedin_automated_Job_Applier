from playwright.sync_api import sync_playwright
import re
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
from dotenv import load_dotenv
load_dotenv()
# ==========================================
# PART 1: THE EMAIL DISPATCHER FUNCTION
# ==========================================
def send_application(recruiter_email):
    # --- CONFIGURATION ---
    sender_email = os.getenv("SENDER_EMAIL")
    app_password = os.getenv("APP_PASSWORD")
    candidate_name = os.getenv("RECIPIENT_NAME", "Aman")
    filename = "resume.pdf" # Make sure this file is in your folder!
    
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recruiter_email
    msg['Subject'] = "Application for Java Developer Role (Contract)"
    
    body = """
    Hello,
    
    I saw your recent post on LinkedIn regarding the Java Developer Contract opening and wanted to submit my application. 
    Please find my resume attached for your review. I look forward to connecting with you.
    
    Best regards,
    Aman
    """
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        with open(filename, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename= {filename}")
            msg.attach(part)
            
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, recruiter_email, msg.as_string())
        server.quit()
        print(f"🚀 Successfully sent application to {recruiter_email}")
        
    except Exception as e:
        print(f"❌ Failed to send email to {recruiter_email}. Error: {e}")


# ==========================================
# PART 2: THE LINKEDIN SCRAPER FUNCTION (UPDATED)
# ==========================================
def scrape_jobs():
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    found_emails = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) 
        context = browser.new_context(storage_state="auth.json") 
        page = context.new_page()
        
        # We will broaden the search a bit to make sure we find matches
        search_url = "https://www.linkedin.com/search/results/content/?datePosted=%22past-24h%22&keywords=Java%20Developer"
        page.goto(search_url)
        
        print("Waiting for LinkedIn to load...")
        time.sleep(7) # Increased wait time to ensure slow elements load
        
        # 📸 THE DIAGNOSIS TRICK: Take a picture of what the bot sees right now
        page.screenshot(path="bot_view.png")
        print("📸 Captured a snapshot of the page as 'bot_view.png'!")
        
        print("Scrolling page to load more posts...")
        for i in range(3):
            page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(4) 
            
        # 🎯 BULLETPROOF APPROACH: Grab ALL visible text on the entire page
        # This completely bypasses tricky hidden CSS class names
        entire_page_text = page.locator("body").inner_text()
        
        # Scan the massive text blob for emails
        emails = re.findall(email_pattern, entire_page_text)
        for email in emails:
            found_emails.add(email)
                
        browser.close()
        
    return list(found_emails)
# ==========================================
# PART 3: THE AUTOMATION MAIN ENGINE
# ==========================================
if __name__ == "__main__":
    print("Step 1: Starting LinkedIn Scraping...")
    recruiter_list = scrape_jobs()
    
    print(f"\nScan complete. Found {len(recruiter_list)} unique recruiter emails.")
    
    # 📝 THIS IS THE NEW PART: This creates a real file in your VS Code folder
    with open("recruiter_emails.txt", "a") as file:
        for email in recruiter_list:
            file.write(f"{email}\n")
    print("💾 Saved found emails to 'recruiter_emails.txt'!")
    
    print("\nStep 2: Launching Email Dispatcher...")
    for email in recruiter_list:
        print(f"Processing application for: {email}")
        send_application(email)
        time.sleep(2) 
        
    print("\nAll tasks completed successfully! 🎉")