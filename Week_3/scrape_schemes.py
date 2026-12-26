import json
import os
from playwright.sync_api import sync_playwright

URL = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
OUTPUT_DIR = "data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "tn_schemes.json")


def scrape_tn_schemes():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with sync_playwright() as p:
        # Launch Chromium in headless mode
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f"Opening {URL} ...")
        page.goto(URL, wait_until="networkidle", timeout=60000)

        # Wait briefly for any dynamic content/tables to finish rendering
        page.wait_for_timeout(2000)

        page_title = page.title()

        # Extract structured table rows if present
        schemes_data = []
        rows = page.locator("table tr")
        row_count = rows.count()

        if row_count > 1:
            print(f"Found {row_count} table rows. Extracting...")
            for i in range(row_count):
                row_text = rows.nth(i).inner_text().strip()
                if row_text:
                    # Try grabbing any link inside the row (often links to scheme details)
                    link_locator = rows.nth(i).locator("a").first
                    link = link_locator.get_attribute("href") if link_locator.count() > 0 else None
                    if link and not link.startswith("http"):
                        link = f"https://www.tn.gov.in/{link.lstrip('/')}"

                    schemes_data.append({
                        "row_index": i,
                        "text": " | ".join(line.strip() for line in row_text.splitlines() if line.strip()),
                        "link": link,
                    })

        # Also capture the full visible body text as a fallback/supplement
        full_text = page.locator("body").inner_text().strip()

        browser.close()

    output = {
        "source_url": URL,
        "page_title": page_title,
        "table_rows_count": len(schemes_data),
        "table_rows": schemes_data,
        "full_text": full_text,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Saved scraped data to {OUTPUT_FILE}")
    print(f"Page Title: {page_title}")
    print(f"Table rows extracted: {len(schemes_data)}")
    print(f"Total characters in full_text: {len(full_text)}")


if __name__ == "__main__":
    scrape_tn_schemes()