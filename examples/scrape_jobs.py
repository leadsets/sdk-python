"""Open roles from a company's careers page, job board and LinkedIn: a hiring signal.

Uses scrape units, included on every plan.

Run: LEADSETS_API_KEY=ls_live_… python examples/scrape_jobs.py
"""

from leadsets import Leadsets, ScrapeUnitsExhaustedError

ls = Leadsets()

try:
    res = ls.scrape.jobs(domain="example.com", max_pages=3)
    print(f"{res.count} open roles at {res.company} (careers page: {res.careers_url or 'none found'})")
    for job in res.jobs:
        print(f"- [{job.source}] {job.title} ({job.location or 'no location'})")
    print("scrape units left:", res.usage.scrape_units_left)
except ScrapeUnitsExhaustedError as e:
    # Paid plans: included units start again at resets_at, or add a pack in Billing. Free: the 50 units are used up.
    when = f"Included units start again at {e.resets_at}." if e.resets_at else "See plans and packs in Billing."
    print("No scrape units left.", when)
