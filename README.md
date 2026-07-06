# Automated LinkedIn Job Application Pipeline

An automated data pipeline built in Python using Playwright and SMTP to scrape active, recent job posts on LinkedIn and distribute candidate applications via email seamlessly.

## Project Architecture
The system is entirely decoupled into a modular pipeline:
1. **Authentication:** Uses Playwright browser contexts to catch and cache active login states into a local session matrix.
2. **Extraction Engine:** Filters the LinkedIn Content ecosystem for posts from the past 24 hours matching specific keyword combinations (`Java Developer` + `Contract`).
3. **Data Parsing:** Utilizes strict regular expression evaluation arrays to extract hidden email coordinates from unstructured text blocks.
4. **Automated Dispatch:** Leverages secure Python standard library SMTP clients to natively connect to mail relays, attach documents, and deliver cold outreach scripts.

## File Directory Structure
```text
├── .gitignore          # Restricts credential files from version control
├── .env.example        # Configuration blueprint for environment variables
├── 1_login.py          # Script for initial manual session state generation
├── 2_scraper.py        # Combined main automation runtime (Scraper + Mailer Engine)
├── README.md           # Technical documentation and deployment guides
└── resume.pdf          # Baseline application document template

----Setup & Deployment Instructions----
1. Prerequisites
Ensure you have Python installed, then set up the required dependencies and automated browser runtimes using your command line interface:

Bash
pip install playwright python-dotenv
playwright install
2. Credential Configuration
Replicate the template environment structure file:

Bash
cp .env.example .env
Open the newly generated local .env file and input your secure Google App Password coordinates.

3. Execution Pipeline
Run the localized login engine once to authenticate and cache your validation tokens into auth.json:

Bash
python 1_login.py
Run the core automated scraper runtime to process text segments and transmit application profiles safely:

Bash
python 2_scraper.py