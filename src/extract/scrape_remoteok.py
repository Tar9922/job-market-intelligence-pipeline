from playwright.sync_api import sync_playwright
import os
import json
import re
from datetime import datetime

# categories to scrape
CATEGORIES = [
    "remote-engineer-jobs",
    "remote-dev-jobs",
    "remote-software-jobs",
    "remote-management-jobs",
    "remote-support-jobs",
    "remote-senior-jobs",
    "remote-technical-jobs",
    "remote-lead-jobs"
]

BASE_URL = "https://remoteok.com"

all_jobs = []

with sync_playwright() as p:

    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for category in CATEGORIES:

        url = f"{BASE_URL}/{category}"
        print(f"Scraping: {url}")

        page.goto(url)

        # wait for JS rendering
        page.wait_for_timeout(4000)

        # trigger lazy loading
        page.mouse.wheel(0, 8000)
        page.wait_for_timeout(2000)

        # find all job title elements (anchor points)
        titles = page.query_selector_all("h2")

        for title_el in titles:

            title = title_el.inner_text().strip()

            # move up to job container
            container = title_el.evaluate_handle("node => node.closest('tr')")

            if container is None:
                continue

            company_el = container.query_selector("h3")
            location_el = container.query_selector("div.location")
            tag_elements = container.query_selector_all(".tag")
            link_el = container.query_selector("a.preventLink")
            time_el = container.query_selector("td.time time")

            company = company_el.inner_text().strip() if company_el else None
            location = location_el.inner_text().strip() if location_el else "Remote"
            job_posted_date = None

            # remove emojis / non-ascii
            location = re.sub(r'[^\x00-\x7F]+', '', location)

            skills = [tag.inner_text().strip() for tag in tag_elements]

            job_url = None

            if time_el:
                job_posted_date = time_el.get_attribute("datetime")
            
            if link_el:
                href = link_el.get_attribute("href")
                if href:
                    job_url = BASE_URL + href

            all_jobs.append({
                "job_title": title,
                "company": company,
                "location": location,
                "skills": skills,
                "job_url": job_url,
                "source": "remoteok",
                "category": category,
                "job_posted_date": job_posted_date,
                "ingestion_date": str(datetime.today().date())
            })

    browser.close()

os.makedirs("data/bronze/remoteok", exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

file_path = f"data/bronze/remoteok/jobs_{timestamp}.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(all_jobs, f, indent=4)

print(f"\nSaved {len(all_jobs)} jobs to {file_path}")