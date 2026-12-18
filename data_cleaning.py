import pandas as pd

nav = pd.read_csv("data/raw/02_nav_history.csv")

print("Before cleaning:", nav.shape)

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(["amfi_code", "date"])

nav = nav.drop_duplicates()

nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

nav = nav[nav["nav"] > 0]

nav.to_csv("data/processed/clean_nav.csv", index=False)

print("After cleaning:", nav.shape)
print("Missing values:", nav.isnull().sum())
print("NAV cleaning completed!")
transactions = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

print("\nTransaction Types:")
print(transactions["transaction_type"].value_counts())

print("\nKYC Status:")
print(transactions["kyc_status"].value_counts())

print("\nInvalid Amounts:")
print((transactions["amount_inr"] <= 0).sum())

print("\nDuplicates:")
print(transactions.duplicated().sum())

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)

transactions["transaction_type"] = (
    transactions["transaction_type"].str.strip()
)

transactions = transactions.drop_duplicates()

transactions = transactions[
    transactions["amount_inr"] > 0
]

transactions.to_csv(
    "data/processed/clean_transactions.csv",
    index=False
)

print("Clean transactions:", transactions.shape)

performance = pd.read_csv("data/raw/07_scheme_performance.csv")

print("\nNegative Sharpe Ratios:")
print((performance["sharpe_ratio"] < 0).sum())

print("\nInvalid Expense Ratios:")
print((~performance["expense_ratio_pct"].between(0.1, 2.5)).sum())

print("\nMissing Values:")
print(performance.isnull().sum())

print("\nDuplicates:")
print(performance.duplicated().sum())

columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in columns:
    performance[col] = pd.to_numeric(
        performance[col], errors="raise"
    )

performance["negative_sharpe"] = performance["sharpe_ratio"] < 0

performance = performance.drop_duplicates()

performance.to_csv(
    "data/processed/clean_performance.csv",
    index=False
)

print("Clean performance:", performance.shape)

fund = pd.read_csv("data/raw/01_fund_master.csv")

fund["launch_date"] = pd.to_datetime(fund["launch_date"])

fund = fund.drop_duplicates()

for col in fund.select_dtypes(include=["object", "string"]):
    fund[col] = fund[col].str.strip()

print("Duplicate AMFI codes:", fund["amfi_code"].duplicated().sum())

fund.to_csv(
    "data/processed/clean_fund_master.csv",
    index=False
)

print("Clean Fund Master:", fund.shape)

aum = pd.read_csv("data/raw/03_aum_by_fund_house.csv")

aum["date"] = pd.to_datetime(aum["date"])

aum["fund_house"] = aum["fund_house"].str.strip()

aum = aum.drop_duplicates()

aum = aum.sort_values(["fund_house", "date"])

print("Invalid AUM:", (aum["aum_crore"] <= 0).sum())

aum.to_csv(
    "data/processed/clean_aum.csv",
    index=False
)

print("Clean AUM:", aum.shape)

sip = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

sip["month"] = pd.to_datetime(sip["month"], format="%Y-%m")

sip = sip.drop_duplicates().sort_values("month")

print("Missing YoY:", sip["yoy_growth_pct"].isnull().sum())

sip.to_csv(
    "data/processed/clean_sip.csv",
    index=False
)

print("Clean SIP:", sip.shape)
category = pd.read_csv("data/raw/05_category_inflows.csv")

category["month"] = pd.to_datetime(
    category["month"], format="%Y-%m"
)

category["category"] = category["category"].str.strip()

category = category.drop_duplicates()
category = category.sort_values(["month", "category"])

category.to_csv(
    "data/processed/clean_category.csv",
    index=False
)

print("Clean Category:", category.shape)

folio = pd.read_csv("data/raw/06_industry_folio_count.csv")

folio["month"] = pd.to_datetime(
    folio["month"], format="%Y-%m"
)

folio = folio.drop_duplicates().sort_values("month")

print("Invalid Folios:", (folio["total_folios_crore"] <= 0).sum())

folio.to_csv(
    "data/processed/clean_folio.csv",
    index=False
)

print("Clean Folio:", folio.shape)

holdings = pd.read_csv("data/raw/09_portfolio_holdings.csv")

holdings["portfolio_date"] = pd.to_datetime(
    holdings["portfolio_date"]
)

holdings["sector"] = holdings["sector"].str.strip()

holdings = holdings.drop_duplicates()

print("Invalid weights:",
      (~holdings["weight_pct"].between(0, 100)).sum())

holdings.to_csv(
    "data/processed/clean_holdings.csv",
    index=False
)

print("Clean Holdings:", holdings.shape)

benchmark = pd.read_csv("data/raw/10_benchmark_indices.csv")

benchmark["date"] = pd.to_datetime(benchmark["date"])

benchmark["index_name"] = benchmark["index_name"].str.strip()

benchmark = benchmark.drop_duplicates()
benchmark = benchmark.sort_values(["index_name", "date"])

print("Invalid prices:", (benchmark["close_value"] <= 0).sum())

benchmark.to_csv(
    "data/processed/clean_benchmark.csv",
    index=False
)

print("Clean Benchmark:", benchmark.shape)