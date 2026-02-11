
from jobfilter import JobFilter
from sheets import connect_sheet, get_existing_job_ids, append_jobs

from scrapers.meta import scrape_meta
from scrapers.apple import scrape_apple
from scrapers.amazon import scrape_amazon
from scrapers.netflix import scrape_netflix
from scrapers.google import scrape_google


def main():
    print("Starting MAANG Job Agent...")

    sheet = connect_sheet()
    existing_ids = get_existing_job_ids(sheet)

    filter_obj = JobFilter()
    all_new_jobs = []

    scrapers = [
        scrape_meta,
        scrape_apple,
        scrape_amazon,
        scrape_netflix,
        scrape_google
    ]

    for scraper in scrapers:
        try:
            jobs = scraper()
            for job in jobs:
                if not job.get("job_id"):
                    continue
                if job["job_id"] in existing_ids:
                    continue
                if filter_obj.should_keep(job):
                    all_new_jobs.append(job)
        except Exception as e:
            print(f"Error in {scraper.__name__}: {e}")

    append_jobs(sheet, all_new_jobs)
    print(f"Added {len(all_new_jobs)} new jobs.")


if __name__ == "__main__":
    main()
