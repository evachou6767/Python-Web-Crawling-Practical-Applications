import csv
import time
import requests

URL = "https://www.scrapethissite.com/pages/ajax-javascript/"
OUTPUT_FILE = "oscar_films.csv"
YEARS = range(2010, 2016)  # 2010 ~ 2015


def fetch_films_by_year(year: int) -> list[dict]:
    params = {
        "ajax": "true",
        "year": year,
    }
    response = requests.get(URL, params=params, timeout=15)
    response.raise_for_status()
    return response.json()


def main():
    all_rows = []

    for year in YEARS:
        films = fetch_films_by_year(year)
        for film in films:
            all_rows.append({
                "year": year,
                "title": film.get("title", ""),
                "nominations": film.get("nominations", 0),
                "awards": film.get("awards", 0),
                "best_picture": bool(film.get("best_picture", False)),
            })
        time.sleep(0.3)  # 避免連續請求過快

    fieldnames = ["year", "title", "nominations", "awards", "best_picture"]
    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"完成！共抓取 {len(all_rows)} 筆資料，已儲存至 {OUTPUT_FILE}")


if __name__ == "__main__":
    main()


