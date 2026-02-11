
import requests

def scrape_amazon():
    jobs = []
    url = "https://www.amazon.jobs/en/search.json"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return jobs

        data = response.json()

        # NOTE: You may need to adjust parsing based on actual API structure
        for item in data.get("jobs", []):
            job = {
                "job_id": item.get("id"),
                "title": item.get("title"),
                "location": item.get("location"),
                "description": item.get("description", ""),
                "company": "Amazon",
                "jd_link": item.get("url"),
                "actual_post_date": item.get("posted_date")
            }
            jobs.append(job)

    except Exception as e:
        print("Error scraping Amazon:", e)

    return jobs
