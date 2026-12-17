
import pandas as pd

# Load the fund master dataset
df = pd.read_csv("data/raw/01_fund_master.csv")
df["launch_date"] = pd.to_datetime(
    df["launch_date"],
    errors="coerce"
)
# Display dataset information
print("Dataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Data Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


# Load NAV history dataset
nav_df = pd.read_csv("data/raw/02_nav_history.csv")
nav_df["date"] = pd.to_datetime(nav_df["date"])
print("\nNAV History Dataset Shape:")
print(nav_df.shape)

print("\nFirst 5 NAV Records:")
print(nav_df.head())

print("\nNAV Data Types:")
print(nav_df.dtypes)

print("\nNAV Missing Values:")
print(nav_df.isnull().sum())
print("\nUpdated NAV Data Types:")
print(nav_df.dtypes)


# Load AUM by Fund House dataset
aum_df = pd.read_csv("data/raw/03_aum_by_fund_house.csv")

# Convert date column
aum_df["date"] = pd.to_datetime(aum_df["date"])

print("\nAUM Dataset Shape:")
print(aum_df.shape)

print("\nFirst 5 AUM Records:")
print(aum_df.head())

print("\nAUM Data Types:")
print(aum_df.dtypes)

print("\nAUM Missing Values:")
print(aum_df.isnull().sum())

sip_df = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

sip_df["month"] = pd.to_datetime(sip_df["month"], format="%Y-%m")

print("\nSIP Dataset:")
print(sip_df.shape)
print(sip_df.head())
print(sip_df.dtypes)
print(sip_df.isnull().sum())

category_df = pd.read_csv("data/raw/05_category_inflows.csv")

category_df["month"] = pd.to_datetime(
    category_df["month"], format="%Y-%m"
)

print("\nCategory Inflows Dataset:")
print(category_df.shape)
print(category_df.head())
print(category_df.dtypes)
print(category_df.isnull().sum())
folio_df = pd.read_csv("data/raw/06_industry_folio_count.csv")

folio_df["month"] = pd.to_datetime(
    folio_df["month"], format="%Y-%m"
)

print("\nIndustry Folio Dataset:")
print(folio_df.shape)
print(folio_df.head())
print(folio_df.dtypes)
print(folio_df.isnull().sum())
performance_df = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

print("\nScheme Performance Dataset:")
print(performance_df.shape)
print(performance_df.head())
print(performance_df.dtypes)
print(performance_df.isnull().sum())
transactions_df = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

transactions_df["transaction_date"] = pd.to_datetime(
    transactions_df["transaction_date"]
)

print("\nInvestor Transactions Dataset:")
print(transactions_df.shape)
print(transactions_df.head())
print(transactions_df.dtypes)
print(transactions_df.isnull().sum())

holdings_df = pd.read_csv(
    "data/raw/09_portfolio_holdings.csv"
)

holdings_df["portfolio_date"] = pd.to_datetime(
    holdings_df["portfolio_date"]
)

print("\nPortfolio Holdings Dataset:")
print(holdings_df.shape)
print(holdings_df.head())
print(holdings_df.dtypes)
print(holdings_df.isnull().sum())

benchmark_df = pd.read_csv(
    "data/raw/10_benchmark_indices.csv"
)

benchmark_df["date"] = pd.to_datetime(
    benchmark_df["date"]
)

print("\nBenchmark Indices Dataset:")
print(benchmark_df.shape)
print(benchmark_df.head())
print(benchmark_df.dtypes)
print(benchmark_df.isnull().sum())

print("\nFund Houses:")
print(df["fund_house"].unique())

print("\nCategories:")
print(df["category"].unique())

print("\nSubcategories:")
print(df["sub_category"].unique())

print("\nRisk Grades:")
print(df["risk_category"].unique())

from pathlib import Path

missing = set(df["amfi_code"]) - set(nav_df["amfi_code"])

report = (
    f"Total schemes: {df['amfi_code'].nunique()}\n"
    f"Missing codes: {sorted(missing)}\n"
    f"Validation: {'PASS' if not missing else 'FAIL'}"
)

print(report)

Path("reports").mkdir(exist_ok=True)
Path("reports/data_quality_report.txt").write_text(report)