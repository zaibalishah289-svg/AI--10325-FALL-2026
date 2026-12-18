import sqlite3
import requests
from bs4 import BeautifulSoup

BASE_URL = "http://quotes.toscrape.com"
DB_NAME = "quotes.db"


# ============================================================
# PART A — Web Scraping Practice (Task 1 & Task 2)
# ============================================================
def get_quotes(url: str) -> list[dict[str, str]]:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    quotes_data = []

    for item in soup.find_all("div", class_="quote"):
        quote_text = item.find("span", class_="text").get_text(strip=True)
        author_name = item.find("small", class_="author").get_text(strip=True)
        quotes_data.append({
            "quote": quote_text,
            "author": author_name,
        })

    return quotes_data


def get_multiple_pages(num_pages: int = 3) -> list[dict[str, str]]:
    all_quotes = []
    for page in range(1, num_pages + 1):
        all_quotes.extend(get_quotes(f"{BASE_URL}/page/{page}/"))
    return all_quotes


# ============================================================
# PART B — SQLite Database Setup & Insert (Task 3 & Task 4)
# ============================================================
def init_db(db_name: str = DB_NAME) -> sqlite3.Connection:
    conn = sqlite3.connect(db_name)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY,
            quote TEXT,
            author TEXT
        )
    """)
    conn.commit()
    return conn


def insert_quotes(conn: sqlite3.Connection, quotes_data: list[dict[str, str]]) -> None:
    rows = [(item["quote"], item["author"]) for item in quotes_data]
    conn.executemany(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        rows,
    )
    conn.commit()


# ============================================================
# PART C — Database Queries (Task 5 & Task 6)
# ============================================================
def run_part_c(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()

    total = cursor.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    print(f"\n[Part C - Task 5] Total rows in DB: {total}")

    first_ten = cursor.execute("SELECT id, author, quote FROM quotes LIMIT 10").fetchall()
    for row in first_ten:
        print(f"  #{row[0]} | {row[1]}: {row[2][:60]}...")

    einstein_quotes = cursor.execute(
        "SELECT quote FROM quotes WHERE author = ?",
        ("Albert Einstein",),
    ).fetchall()
    print(f"[Part C - Task 6] Albert Einstein quotes: {len(einstein_quotes)}")

    top_authors = cursor.execute("""
        SELECT author, COUNT(*) AS total
        FROM quotes
        GROUP BY author
        ORDER BY total DESC
        LIMIT 5
    """).fetchall()
    print("[Part C - Task 6] Top 5 authors:")
    for author, count in top_authors:
        print(f"  {author}: {count}")


# ============================================================
# PART D — Updating & Cleaning Data (Task 7 & Task 8)
# ============================================================
def run_part_d(conn: sqlite3.Connection) -> None:
    conn.execute(
        "UPDATE quotes SET author = ? WHERE author = ?",
        ("Albert Einstein (Verified)", "Albert Einstein"),
    )
    deleted = conn.execute(
        "DELETE FROM quotes WHERE LENGTH(quote) < 30"
    ).rowcount
    conn.commit()
    print(f"\n[Part D] Updated Einstein rows; deleted {deleted} short quotes (<30 chars).")


# ============================================================
# PART E — Mini Pipeline Report
# ============================================================
def run_part_e(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    total_quotes = cursor.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    unique_authors = cursor.execute("SELECT COUNT(DISTINCT author) FROM quotes").fetchone()[0]
    top_author = cursor.execute("""
        SELECT author, COUNT(*) AS c
        FROM quotes
        GROUP BY author
        ORDER BY c DESC
        LIMIT 1
    """).fetchone()
    print(f"\n[Part E] Final Report -> Quotes: {total_quotes}, Authors: {unique_authors}, Top: {top_author}")


# ============================================================
# ETHICAL CHECK — robots.txt Preview
# ============================================================
def check_robots_txt() -> None:
    response = requests.get(f"{BASE_URL}/robots.txt", timeout=15)
    lines = response.text.splitlines()[:20]
    print("\n[robots.txt - First 20 lines]")
    for line in lines:
        print(" ", line)


# ============================================================
# MAIN RUNNER
# ============================================================
if __name__ == "__main__":
    page1 = get_quotes(f"{BASE_URL}/page/1/")
    print(f"[Part A - Task 1] Page 1 quotes: {len(page1)}")

    all_quotes = get_multiple_pages(3)
    print(f"[Part A - Task 2] 3-page quotes: {len(all_quotes)}")

    conn = init_db(DB_NAME)
    conn.execute("DELETE FROM quotes")
    conn.commit()
    insert_quotes(conn, all_quotes)

    run_part_c(conn)
    run_part_d(conn)
    run_part_e(conn)
    conn.close()

    check_robots_txt()
