import csv
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def scrape_dawn_search_results() -> list[dict[str, str]]:
    """Scrape Dawn search results for the given query using Selenium."""
    url = "https://www.dawn.com/search?cx=016184311056644083324:a1i8yd7zymy&cof=FORID:10&ie=UTF-8&q=PAKISTAN+GARBAGE"
    extracted_data: list[dict[str, str]] = []
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)

        WebDriverWait(driver, 15).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "gsc-result"))
        )

        results = driver.find_elements(By.CLASS_NAME, "gsc-result")

        for result in results:
            try:
                title_element = result.find_element(By.CLASS_NAME, "gs-title")
                link = title_element.find_element(By.TAG_NAME, "a").get_attribute("href")
                title = title_element.text.strip()

                try:
                    snippet = result.find_element(By.CLASS_NAME, "gs-snippet").text.strip()
                except Exception:
                    snippet = "No snippet"

                extracted_data.append(
                    {
                        "title": title,
                        "link": link,
                        "snippet": snippet,
                    }
                )
            except Exception:
                continue

        # Required polite crawl delay to reduce server load.
        time.sleep(1)
    finally:
        driver.quit()

    return extracted_data


def save_to_csv(rows: list[dict[str, str]], output_file: str = "data.csv") -> None:
    if not rows:
        raise ValueError("No data was scraped, CSV file was not created.")

    fieldnames = ["title", "link", "snippet"]
    with open(output_file, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    scraped_rows = scrape_dawn_search_results()
    save_to_csv(scraped_rows, output_file="data.csv")
    print(f"Scraping complete. Saved {len(scraped_rows)} rows to data.csv")


if __name__ == "__main__":
    main()