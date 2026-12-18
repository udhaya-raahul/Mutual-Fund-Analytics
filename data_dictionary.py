import sqlite3

conn = sqlite3.connect("db/bluestock_mf.db")

sources = {
    "dim_fund": "01_fund_master.csv",
    "dim_date": "Python-generated calendar",
    "fact_nav": "02_nav_history.csv",
    "fact_aum": "03_aum_by_fund_house.csv",
    "fact_sip_industry": "04_monthly_sip_inflows.csv",
    "fact_category_inflows": "05_category_inflows.csv",
    "fact_folio": "06_industry_folio_count.csv",
    "fact_performance": "07_scheme_performance.csv",
    "fact_transactions": "08_investor_transactions.csv",
    "fact_portfolio": "09_portfolio_holdings.csv",
    "fact_benchmark": "10_benchmark_indices.csv"
}

with open("data_dictionary.md", "w", encoding="utf-8") as file:
    file.write("# Mutual Fund Analytics - Data Dictionary\n\n")

    for table, source in sources.items():
        columns = conn.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()

        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        file.write(f"## {table}\n\n")
        file.write(f"**Source:** {source}\n\n")
        file.write(f"**Records:** {count}\n\n")
        file.write("| Column | Data Type | Primary Key |\n")
        file.write("|---|---|---|\n")

        for col in columns:
            key = "Yes" if col[5] else "No"
            file.write(f"| {col[1]} | {col[2]} | {key} |\n")

        file.write("\n")

conn.close()

print("Data dictionary generated successfully!")