import requests
import re

EMAIL_PATTERN = r"[a-zA-Z0-9%._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

COMMON_PAGES = [
    "",
    "/contact",
    "/contact-us",
    "/about",
    "/about-us"
]

def find_emails(websites):
    results = []

    for site in websites:
        for page in COMMON_PAGES:
            url = site.rstrip("/") + page
            try:
                response = requests.get(url, timeout=5)
                emails = re.findall(EMAIL_PATTERN, response.text)

                for email in emails:
                    results.append({
                        "website": site,
                        "source_page": page if page else "home",
                        "email": email
                    })

            except:
                pass
            
    return results