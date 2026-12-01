import sqlite3
import time
from datetime import datetime
import requests

API_URL = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"
DB_NAME = "youbike.db"
TABLE_NAME = "snapshots"
INTERVAL_SECONDS = 30
DURATION_SECONDS = 180  # 3 分鐘


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fetched_at TEXT NOT NULL,
            sno TEXT NOT NULL,
            sna TEXT NOT NULL,
            sarea TEXT,
            quantity INTEGER,
            available_rent_bikes INTEGER,
            available_return_bikes INTEGER,
            mday TEXT,
            latitude REAL,
            longitude REAL,
            ar TEXT
        )
        """
    )
    conn.commit()


def fetch_youbike_data() -> list[dict]:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise ValueError("預期 API 回傳 JSON 陣列格式")
    return data


def save_snapshot(conn: sqlite3.Connection, fetched_at: str, stations: list[dict]) -> int:
    rows = []
    for item in stations:
        rows.append((
            fetched_at,
            str(item.get("sno", "")),
            str(item.get("sna", "")),
            item.get("sarea"),
            item.get("quantity"),
            item.get("available_rent_bikes"),
            item.get("available_return_bikes"),
            item.get("mday"),
            item.get("latitude"),
            item.get("longitude"),
            item.get("ar"),
        ))

    conn.executemany(
        f"""
        INSERT INTO {TABLE_NAME} (
            fetched_at, sno, sna, sarea, quantity,
            available_rent_bikes, available_return_bikes,
            mday, latitude, longitude, ar
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    conn.commit()
    return len(rows)


def main() -> None:
    conn = sqlite3.connect(DB_NAME)
    try:
        init_db(conn)
        start_time = time.monotonic()
        round_num = 0

        while True:
            elapsed = time.monotonic() - start_time
            if elapsed > DURATION_SECONDS:
                break

            round_num += 1
            fetched_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                stations = fetch_youbike_data()
                count = save_snapshot(conn, fetched_at, stations)
                print(f"[{fetched_at}] 第 {round_num} 次擷取完成：寫入 {count} 筆站點資料")
            except Exception as exc:
                print(f"[{fetched_at}] 第 {round_num} 次擷取失敗：{exc}")

            remaining = DURATION_SECONDS - (time.monotonic() - start_time)
            if remaining <= 0:
                break
            time.sleep(min(INTERVAL_SECONDS, remaining))

        print(f"全部完成！資料庫已儲存至 {DB_NAME}（資料表：{TABLE_NAME}）")
    finally:
        conn.close()


if __name__ == "__main__":
    main()