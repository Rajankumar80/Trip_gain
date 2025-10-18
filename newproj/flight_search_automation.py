import json
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

def run_search(origin, destination, journey_date):
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.budgetticket.in", timeout=60000)

        # TODO: replace these with the real input fields (inspect site)
        try:
            page.fill("input[name=from]", 'Banglore')
            page.fill("input[name='destination']", 'mumbai')
            page.fill("input[name='journey_date']", '19-01-2026')
            page.click("button[type='submit']")
        except Exception as e:
            print("Form interaction failed:", e)

        # Wait for results
        page.wait_for_timeout(5000)

        flight_cards = page.query_selector_all(".flight-card")  # placeholder selector
        for card in flight_cards:
            try:
                airline = card.query_selector(".airline-name").inner_text().strip()
                flight_number = card.query_selector(".flight-no").inner_text().strip()
                departure = card.query_selector(".dep-time").inner_text().strip()
                arrival = card.query_selector(".arr-time").inner_text().strip()
                price = card.query_selector(".price").inner_text().strip()
            except Exception:
                continue

            results.append({
                "airline": airline,
                "flight_number": flight_number,
                "departure": departure,
                "arrival": arrival,
                "price": price,
                "origin": origin,
                "destination": destination,
                "searchdatetime": datetime.now(timezone.utc).isoformat()
            })

        browser.close()
    return results
