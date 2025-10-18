# flight_search_api.py
import json
from fastapi import FastAPI, Query, HTTPException
from typing import Optional
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

app = FastAPI()

def scrape_budgetticket(origin: str, destination: str, journey_date: str):
    # This encapsulates the scraping logic but simplified
    # For reliability in an API, consider running Playwright in a background process or queue.
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://www.budgetticket.in", timeout=60000)
        # --- replicate the same logic as flight_search_automation.run_search(), or import it
        # For brevity, returning an example static structure
        now = datetime.now(timezone.utc).isoformat()
        sample = [
            {
                "airline": "IndiGo",
                "flight_number": "6E-123",
                "departure": "06:30",
                "arrival": "09:10",
                "price": "₹5,450",
                "origin": origin,
                "destination": destination,
                "searchdatetime": now
            }
        ]
        browser.close()
        return sample

@app.get("/")
def flight_search(
    origin: Optional[str] = Query(None),
    destination: Optional[str] = Query(None),
    journey_date: Optional[str] = Query(None)
):
    if not all([origin, destination, journey_date]):
        return {"message": "Please provide origin, destination, and journey_date"}
    return scrape_budgetticket(origin, destination, journey_date)
