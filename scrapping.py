import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")
items = soup.select("div.card-content")

data = []
for item in items:
    job_title = item.select_one("h2.title")
    company_name = item.select_one("h3.company")
    location = item.select_one("p.location")
    job_link = item.select("a.card-footer-item")[1]

    data.append({
        "Job Title": job_title.get_text(strip=True) if job_title else None,
        "Company Name": company_name.get_text(strip=True) if company_name else None,
        "Location": location.get_text(strip=True) if location else None,
        "Job Link": job_link["href"] if job_link else None
    })

df = pd.DataFrame(data)
df.to_csv("fake_jobs.csv", index=False)
print(df.head())