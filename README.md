# Project Name: Dawn Search Web Scraper

### 1. Project Overview
* **Target Website:** https://www.dawn.com/search?cx=016184311056644083324:a1i8yd7zymy&cof=FORID:10&ie=UTF-8&q=PAKISTAN+GARBAGE
* **Data Fields Extracted:** Title, Link, Snippet
* **Tools Used:** Python, Selenium

### 2. Setup Instructions
1. Clone this repo: `git clone [Your Link]`
2. Install dependencies: `pip install -r requirements.txt`
3. Run script: `python main.py`

### 3. Challenges & Solutions
* One challenge was waiting for the search results to load before reading them. This was solved by using Selenium explicit waits for the result container and then safely handling missing snippets with a fallback value.
