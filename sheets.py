
import os
import json
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

SOURCE_CATEGORY = "MAANG"

def connect_sheet():
    creds_dict = json.loads(os.environ["GOOGLE_CREDENTIALS"])

    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
    client = gspread.authorize(creds)

    sheet = client.open(os.environ["GOOGLE_SHEET_NAME"]).sheet1
    return sheet


def get_existing_job_ids(sheet):
    records = sheet.get_all_records()
    return set(row["Job ID"] for row in records)


def append_jobs(sheet, jobs):
    today = datetime.today().strftime("%Y-%m-%d")

    rows = []
    for job in jobs:
        rows.append([
            job["job_id"],
            job["title"],
            job["company"],
            job["location"],
            job["jd_link"],
            job["actual_post_date"],
            today,
            SOURCE_CATEGORY
        ])

    if rows:
        sheet.append_rows(rows)
