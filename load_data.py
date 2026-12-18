import pandas as pd
import sqlite3

conn = sqlite3.connect("db/bluestock_mf.db")
conn.execute("PRAGMA foreign_keys = ON")

dates = pd.date_range("2022-01-01", "2026-12-31")

for d in dates:
    conn.execute("""
        INSERT OR IGNORE INTO dim_date
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        int(d.strftime("%Y%m%d")),
        d.strftime("%Y-%m-%d"),
        d.year,
        d.month,
        d.quarter,
        int(d.weekday() < 5)
    ))

conn.commit()

print("Dates loaded:",
      conn.execute("SELECT COUNT(*) FROM dim_date").fetchone()[0])
fund = pd.read_csv(
    "data/processed/clean_fund_master.csv",
    dtype={"amfi_code": str}
)

if conn.execute("SELECT COUNT(*) FROM dim_fund").fetchone()[0] == 0:
    fund.to_sql(
        "dim_fund",
        conn,
        if_exists="append",
        index=False
    )

print("Funds loaded:",
      conn.execute("SELECT COUNT(*) FROM dim_fund").fetchone()[0])
nav = pd.read_csv(
    "data/processed/clean_nav.csv",
    dtype={"amfi_code": str}
)

nav = nav.sort_values(["amfi_code", "date"])

nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

if conn.execute("SELECT COUNT(*) FROM fact_nav").fetchone()[0] == 0:
    nav.to_sql(
        "fact_nav",
        conn,
        if_exists="append",
        index=False
    )

print("NAV loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_nav").fetchone()[0])
transactions = pd.read_csv(
    "data/processed/clean_transactions.csv",
    dtype={"amfi_code": str}
)

if conn.execute("SELECT COUNT(*) FROM fact_transactions").fetchone()[0] == 0:
    transactions.to_sql(
        "fact_transactions",
        conn,
        if_exists="append",
        index=False
    )

print("Transactions loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_transactions").fetchone()[0])
performance = pd.read_csv(
    "data/processed/clean_performance.csv",
    dtype={"amfi_code": str}
)

if conn.execute("SELECT COUNT(*) FROM fact_performance").fetchone()[0] == 0:
    performance.to_sql(
        "fact_performance",
        conn,
        if_exists="append",
        index=False
    )

print("Performance loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_performance").fetchone()[0])
holdings = pd.read_csv(
    "data/processed/clean_holdings.csv",
    dtype={"amfi_code": str}
)

if conn.execute("SELECT COUNT(*) FROM fact_portfolio").fetchone()[0] == 0:
    holdings.to_sql(
        "fact_portfolio",
        conn,
        if_exists="append",
        index=False
    )

print("Holdings loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_portfolio").fetchone()[0])
aum = pd.read_csv("data/processed/clean_aum.csv")

if conn.execute("SELECT COUNT(*) FROM fact_aum").fetchone()[0] == 0:
    aum.to_sql(
        "fact_aum",
        conn,
        if_exists="append",
        index=False
    )

print("AUM loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_aum").fetchone()[0])
sip = pd.read_csv("data/processed/clean_sip.csv")

if conn.execute("SELECT COUNT(*) FROM fact_sip_industry").fetchone()[0] == 0:
    sip.to_sql(
        "fact_sip_industry",
        conn,
        if_exists="append",
        index=False
    )

print("SIP loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_sip_industry").fetchone()[0])
category = pd.read_csv("data/processed/clean_category.csv")

if conn.execute("SELECT COUNT(*) FROM fact_category_inflows").fetchone()[0] == 0:
    category.to_sql(
        "fact_category_inflows",
        conn,
        if_exists="append",
        index=False
    )

print("Category loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_category_inflows").fetchone()[0])
folio = pd.read_csv("data/processed/clean_folio.csv")

if conn.execute("SELECT COUNT(*) FROM fact_folio").fetchone()[0] == 0:
    folio.to_sql(
        "fact_folio",
        conn,
        if_exists="append",
        index=False
    )

print("Folio loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_folio").fetchone()[0])
benchmark = pd.read_csv("data/processed/clean_benchmark.csv")

if conn.execute("SELECT COUNT(*) FROM fact_benchmark").fetchone()[0] == 0:
    benchmark.to_sql(
        "fact_benchmark",
        conn,
        if_exists="append",
        index=False
    )

print("Benchmark loaded:",
      conn.execute("SELECT COUNT(*) FROM fact_benchmark").fetchone()[0])
print("\nDatabase Integrity Check:")

result = conn.execute("PRAGMA integrity_check").fetchone()
print("Integrity:", result[0])

errors = conn.execute("PRAGMA foreign_key_check").fetchall()
print("Foreign key errors:", len(errors))
conn.close()
