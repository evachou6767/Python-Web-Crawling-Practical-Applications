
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

SCREENSHOT_DIR = "screenshots"
ERROR_DIR = "errors"

os.makedirs(SCREENSHOT_DIR, exist_ok=True)
os.makedirs(ERROR_DIR, exist_ok=True)


# ==========================================
# 2. 全臺灣 22 個縣市及 CID
# ==========================================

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


# ==========================================
# 3. 預報時段
# ==========================================

PERIODS = [
    "今晚明晨",
    "明日白天",
    "明日晚上"
]


# ==========================================
# 4. 溫度及體感設定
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
# 5. 擷取溫度
# ==========================================

def find_temperature(text):

    matches = TEMP_PATTERN.findall(text)

    if matches:

        return re.sub(
            r"\s+",
            "",
            matches[0]
        )

    return ""


# ==========================================
# 6. 擷取體感描述
# ==========================================

def find_feeling(text):

    for keyword in FEELING_KEYWORDS:

        if keyword in text:
            return keyword

    return ""


# ==========================================
# 7. 整理網頁元素內容
# ==========================================

def get_element_content(element):

    contents = []

    try:

        text = element.text

        if text:
            contents.append(text)

    except Exception:
        pass

    descendants = element.find_elements(
        By.XPATH,
        ".//*"
    )

    elements = [element] + descendants

    for item in elements:

        for attribute in [
            "alt",
            "title",
            "aria-label"
        ]:

            try:

                value = item.get_attribute(attribute)

                if value:
                    contents.append(value)

            except Exception:
                pass

    return " ".join(contents)


# ==========================================
# 8. 判斷區塊是否包含其他預報時段
# ==========================================

def contains_other_period(content, target_period):

    for period in PERIODS:

        if period == target_period:
            continue

        if period in content:
            return True

    return False


# ==========================================
# 9. 擷取指定時段資料
# ==========================================

def get_period_data(driver, county, period):

    print(f"\n    正在搜尋：{period}")

    temperature = ""
    feeling = ""

    elements = driver.find_elements(
        By.XPATH,
        f"//*[normalize-space(text())='{period}']"
    )

    print("    找到時段標籤數量：", len(elements))

    # 儲存最佳候選結果
    best_result = None
    best_level = 999

    for element in elements:

        parent = element

        # 從最接近的父元素開始往上搜尋
        for level in range(1, 9):

            try:

                parent = parent.find_element(
                    By.XPATH,
                    ".."
                )

                content = get_element_content(parent)

                # 必須包含指定時段
                if period not in content:
                    continue

                # 排除同時包含其他預報時段的區塊
                if contains_other_period(content, period):
                    continue

                # 擷取該區塊的溫度及體感
                found_temp = find_temperature(content)

                found_feeling = find_feeling(content)

                score = (
                    (2 if found_temp else 0)
                    +
                    (1 if found_feeling else 0)
                )

                print(
                    f"    第 {level} 層父元素："
                    f"溫度={found_temp}, "
                    f"體感={found_feeling}"
                )

                # 優先選擇距離時段標籤最近的完整區塊
                if score == 3 and level < best_level:

                    best_level = level

                    best_result = {
                        "溫度": found_temp,
                        "體感描述": found_feeling
                    }

                # 若尚未找到完整資料，保留較佳候選結果
                elif score > 0 and best_result is None:

                    best_result = {
                        "溫度": found_temp,
                        "體感描述": found_feeling
                    }

                if best_level == level:
                    break

            except Exception:
                break

    # 使用最佳候選結果
    if best_result is not None:

        temperature = best_result["溫度"]
        feeling = best_result["體感描述"]

    print("    最終溫度：", temperature)
    print("    最終體感描述：", feeling)

    if not temperature or not feeling:

        print("    <警告> 此時段資料擷取不完整")

    return {
        "縣市": county,
        "時段": period,
        "溫度": temperature,
        "體感描述": feeling
    }


# ==========================================
# 10. Chrome 無頭模式設定
# ==========================================

options = webdriver.ChromeOptions()

# 無頭模式
options.add_argument("--headless=new")

# 視窗大小
options.add_argument("--window-size=1920,1080")

# 其他設定
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

options.add_argument(
    "--disable-blink-features=AutomationControlled"
)

# 建立瀏覽器
driver = webdriver.Chrome(options=options)

wait = WebDriverWait(driver, 30)


# ==========================================
# 11. 爬取全臺灣縣市
# ==========================================

all_data = []

success_count = 0
error_count = 0

try:

    total_count = len(COUNTIES)

    for index, (county, cid) in enumerate(
        COUNTIES.items(),
        start=1
    ):

        print("\n================================")
        print(f"縣市進度：{index}/{total_count}")
        print(f"目前縣市：{county}")
        print("================================")

        url = BASE_URL + cid

        county_data = []

        try:

            # 開啟網頁
            driver.get(url)

            # 等待網頁載入
            wait.until(
                lambda d: d.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            # 等待 JavaScript 動態資料載入
            time.sleep(3)

            # 擷取三個時段
            for period in PERIODS:

                result = get_period_data(
                    driver,
                    county,
                    period
                )

                county_data.append(result)

                time.sleep(0.5)

            # 判斷三個時段是否全部成功
            is_success = all(
                row["溫度"] and row["體感描述"]
                for row in county_data
            )

            # 加入總資料
            all_data.extend(county_data)

            if is_success:

                # 成功：儲存截圖
                screenshot_path = os.path.join(
                    SCREENSHOT_DIR,
                    f"{county}.png"
                )

                driver.save_screenshot(
                    screenshot_path
                )

                success_count += 1

                print("\n<成功>")
                print("縣市：", county)
                print("截圖：", screenshot_path)

            else:

                # 失敗：儲存截圖及 HTML
                screenshot_path = os.path.join(
                    ERROR_DIR,
                    f"{county}.png"
                )

                html_path = os.path.join(
                    ERROR_DIR,
                    f"{county}.html"
                )

                driver.save_screenshot(
                    screenshot_path
                )

                with open(
                    html_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        driver.page_source
                    )

                error_count += 1

                print("\n<失敗>")
                print("縣市：", county)
                print("截圖：", screenshot_path)
                print("HTML：", html_path)

        except Exception as e:

            print("\n<發生錯誤>")
            print("縣市：", county)
            print("錯誤訊息：", e)

            # 保留已取得資料
            all_data.extend(county_data)

            # 補上尚未取得的時段
            existing_periods = [
                row["時段"]
                for row in county_data
            ]

            for period in PERIODS:

                if period not in existing_periods:

                    all_data.append({
                        "縣市": county,
                        "時段": period,
                        "溫度": "",
                        "體感描述": ""
                    })

            # 儲存錯誤截圖及 HTML
            screenshot_path = os.path.join(
                ERROR_DIR,
                f"{county}.png"
            )

            html_path = os.path.join(
                ERROR_DIR,
                f"{county}.html"
            )

            try:

                driver.save_screenshot(
                    screenshot_path
                )

                with open(
                    html_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        driver.page_source
                    )

                print("錯誤截圖：", screenshot_path)
                print("錯誤 HTML：", html_path)

            except Exception as save_error:

                print(
                    "錯誤檔案儲存失敗：",
                    save_error
                )

            error_count += 1

finally:

    # 關閉瀏覽器
    driver.quit()


# ==========================================
# 12. 儲存 CSV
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
    print("請先關閉 Excel 開啟的 CSV 檔案。")


# ==========================================
# 13. 最後統計
# ==========================================

print("\n================================")
print("全臺灣天氣爬蟲執行完成")
print("================================")

print("縣市總數：", len(COUNTIES))
print("成功縣市：", success_count)
print("失敗縣市：", error_count)

print("CSV 資料筆數：", len(all_data))

print(
    "成功截圖資料夾：",
    os.path.abspath(SCREENSHOT_DIR)
)

print(
    "錯誤紀錄資料夾：",
    os.path.abspath(ERROR_DIR)
)

print("\n程式執行結束！")
