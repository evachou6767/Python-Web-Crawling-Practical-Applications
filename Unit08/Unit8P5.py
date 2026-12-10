
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

import csv
import time
import re
import os


# ==========================================
# 1. 基本設定
# ==========================================

BASE_URL = (
    "https://www.cwa.gov.tw/V8/C/W/County/"
    "County.html?CID="
)

OUTPUT_FILE = "cwa_county_forecast.csv"

# 全臺灣 22 個縣市及對應 CID
COUNTIES = {
    "基隆市": "10017",
    "臺北市": "63",
    "新北市": "65",
    "桃園市": "68",
    "新竹市": "10018",
    "新竹縣": "10004",
    "苗栗縣": "10005",
    "臺中市": "66",
    "彰化縣": "10007",
    "南投縣": "10008",
    "雲林縣": "10009",
    "嘉義市": "10020",
    "嘉義縣": "10010",
    "臺南市": "67",
    "高雄市": "64",
    "屏東縣": "10013",
    "宜蘭縣": "10002",
    "花蓮縣": "10015",
    "臺東縣": "10014",
    "澎湖縣": "10016",
    "金門縣": "09020",
    "連江縣": "09007"
}

# 三個預報時段
PERIODS = [
    "今晚明晨",
    "明日白天",
    "明日晚上"
]

all_data = []


# ==========================================
# 2. 溫度格式
# ==========================================

TEMP_PATTERN = re.compile(
    r"(?<!\d)\d{1,2}\s*[-~～－至]\s*\d{1,2}(?!\d)"
)

FEELING_KEYWORDS = [
    "稍有寒意",
    "寒冷",
    "舒適",
    "悶熱",
    "偏冷",
    "涼",
    "熱"
]


# ==========================================
# 3. 擷取溫度
# ==========================================

def find_temperature(text):

    matches = TEMP_PATTERN.findall(text)

    if matches:
        return matches[0].strip()

    return ""


# ==========================================
# 4. 擷取體感描述
# ==========================================

def find_feeling(text):

    for keyword in FEELING_KEYWORDS:

        if keyword in text:
            return keyword

    return ""


# ==========================================
# 5. 擷取單一時段資料
# ==========================================

def get_period_data(driver, county, period):

    print(f"    搜尋時段：{period}")

    temperature = ""
    feeling = ""

    elements = driver.find_elements(
        By.XPATH,
        f"//*[normalize-space(text())='{period}']"
    )

    checked = set()

    for element in elements:

        parent = element

        # 往上尋找包含時段、溫度、體感的區塊
        for level in range(1, 7):

            try:

                parent = parent.find_element(
                    By.XPATH, ".."
                )

                html = parent.get_attribute(
                    "outerHTML"
                )

                if html in checked:
                    continue

                checked.add(html)

                text = parent.text.strip()

                if not text or len(text) > 2000:
                    continue

                if period not in text:
                    continue

                found_temp = find_temperature(text)

                found_feeling = find_feeling(text)

                if found_temp:

                    temperature = found_temp
                    feeling = found_feeling

                    break

                elif found_feeling and not feeling:

                    feeling = found_feeling

            except Exception:
                continue

        if temperature:
            break

    print("    溫度：", temperature)
    print("    體感描述：", feeling)

    return {
        "縣市": county,
        "時段": period,
        "溫度": temperature,
        "體感描述": feeling
    }


# ==========================================
# 6. 啟動 Chrome
# ==========================================

options = webdriver.ChromeOptions()

options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

wait = WebDriverWait(driver, 30)


# ==========================================
# 7. 爬取全臺灣 22 個縣市
# ==========================================

try:

    total_count = len(COUNTIES)

    for index, (county, cid) in enumerate(
        COUNTIES.items(), start=1
    ):

        print("\n================================")
        print(
            f"縣市進度：{index}/{total_count}"
        )
        print("目前縣市：", county)
        print("================================")

        url = BASE_URL + cid

        try:

            # 開啟各縣市預報網頁
            driver.get(url)

            # 等待網頁載入
            wait.until(
                lambda d: d.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            time.sleep(3)

            # 依序擷取三個時段
            for period in PERIODS:

                result = get_period_data(
                    driver,
                    county,
                    period
                )

                all_data.append(result)

                time.sleep(0.5)

        except Exception as e:

            print("縣市爬取發生錯誤：", county)
            print("錯誤訊息：", e)

            # 即使發生錯誤，也保留三筆資料
            for period in PERIODS:

                all_data.append({
                    "縣市": county,
                    "時段": period,
                    "溫度": "",
                    "體感描述": ""
                })

finally:

    driver.quit()


# ==========================================
# 8. 儲存 CSV
# ==========================================

print("\n================================")
print("開始儲存 CSV")
print("================================")

try:

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        fieldnames = [
            "縣市",
            "時段",
            "溫度",
            "體感描述"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(all_data)

    print("CSV 儲存成功！")

    print(
        "檔案位置：",
        os.path.abspath(OUTPUT_FILE)
    )

except PermissionError:

    print("CSV 儲存失敗！")
    print("請關閉 Excel 開啟的 CSV 檔案。")


# ==========================================
# 9. 統計爬取結果
# ==========================================

print("\n================================")
print("全臺灣天氣預報爬取完成")
print("================================")

success_count = sum(
    1 for row in all_data
    if row["溫度"] and row["體感描述"]
)

print("資料總筆數：", len(all_data))
print("溫度及體感皆取得：", success_count)

print("\n各縣市爬取結果：")

for county in COUNTIES:

    county_data = [
        row for row in all_data
        if row["縣市"] == county
    ]

    count = sum(
        1 for row in county_data
        if row["溫度"]
    )

    print(
        f"{county}：取得 {count}/3 個時段溫度"
    )

print("\n程式執行結束！")
