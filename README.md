# Advanced Email Scraper v2 (Python)

An industry-style Python project that scrapes real email addresses
from websites by crawling not only the homepage but also Contact
and About pages.  
The project cleans duplicate data and exports the final leads into a
CSV file.

This version is an upgraded, professional version of a basic email
scraper and is suitable for portfolio showcase and freelancing.

---

## 🚀 Features

- Reads website URLs from a text file
- Crawls multiple pages per website:
  - Home page
  - Contact / Contact-Us
  - About / About-Us
- Extracts emails using regular expressions (regex)
- Converts emails to lowercase
- Removes duplicate email leads
- Tracks the source page (home / contact / about)
- Exports clean leads into a CSV file

---

## 🗂


---

## 🧠 How It Works

1. websites.txt contains a list of website URLs  
2. website_scraper.py reads all URLs into a Python list  
3. email_finder.py visits:
   - home page  
   - contact pages  
   - about pages  
   and extracts emails  
4. cleaner.py:
   - converts emails to lowercase  
   - removes duplicate email entries  
5. utils.py saves the final clean data into a CSV file  
6. main.py controls the complete workflow  

---

## ⚙️ Installation

### 1️⃣ Clone the repository
`bash
git clone https://github.com/USERNAME/advanced_email_scraper_v2.git
cd advanced_email_scraper_v2


2️⃣ Install dependencies
pip install -r requirements.txt

▶️ How to Run
Add websites in:
data/websites.txt

Example:
https://httpbin.org
https://example.com


Run the project:
python main.py


📄 Output
After successful execution, the output file will be created at:
data/clean_emails.csv

Sample Output:
website,source_page,email
https://httpbin.org,home,me@kennethreitz.org


⚠️ Important Notes
Not all websites contain visible email addresses
Many websites hide emails using JavaScript
Empty output does NOT mean the code is wrong
Always scrape websites ethically and responsibly


🛠️ Tech Stack
Python
requests
Regular Expressions (regex)
CSV file handling


🔮 Future Improvements
Email validation (filter fake / image emails)
User-Agent and headers handling
Retry and rate-limit logic
Proxy support
Freelancing-ready CLI version


👤 Author
Prateek Gupta
Aspiring Python Developer
Lead Generation & Automation Projects


📜 Disclaimer
This project is built for learning, practice, and portfolio purposes. Always respect website terms of service and local laws when scraping data.