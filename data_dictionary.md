# Mutual Fund Analytics - Data Dictionary

## dim_fund

**Source:** 01_fund_master.csv

**Records:** 40

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | TEXT | Yes |
| fund_house | TEXT | No |
| scheme_name | TEXT | No |
| category | TEXT | No |
| sub_category | TEXT | No |
| plan | TEXT | No |
| launch_date | DATE | No |
| benchmark | TEXT | No |
| expense_ratio_pct | REAL | No |
| exit_load_pct | REAL | No |
| min_sip_amount | INTEGER | No |
| min_lumpsum_amount | INTEGER | No |
| fund_manager | TEXT | No |
| risk_category | TEXT | No |
| sebi_category_code | TEXT | No |

## dim_date

**Source:** Python-generated calendar

**Records:** 1826

| Column | Data Type | Primary Key |
|---|---|---|
| date_id | INTEGER | Yes |
| date | TEXT | No |
| year | INTEGER | No |
| month | INTEGER | No |
| quarter | INTEGER | No |
| is_weekday | INTEGER | No |

## fact_nav

**Source:** 02_nav_history.csv

**Records:** 46000

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | TEXT | Yes |
| date | TEXT | Yes |
| nav | REAL | No |
| daily_return | REAL | No |

## fact_aum

**Source:** 03_aum_by_fund_house.csv

**Records:** 90

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| fund_house | TEXT | Yes |
| aum_lakh_crore | REAL | No |
| aum_crore | REAL | No |
| num_schemes | INTEGER | No |

## fact_sip_industry

**Source:** 04_monthly_sip_inflows.csv

**Records:** 48

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| sip_inflow_crore | REAL | No |
| active_sip_accounts_crore | REAL | No |
| new_sip_accounts_lakh | REAL | No |
| sip_aum_lakh_crore | REAL | No |
| yoy_growth_pct | REAL | No |

## fact_category_inflows

**Source:** 05_category_inflows.csv

**Records:** 144

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| category | TEXT | Yes |
| net_inflow_crore | REAL | No |

## fact_folio

**Source:** 06_industry_folio_count.csv

**Records:** 21

| Column | Data Type | Primary Key |
|---|---|---|
| month | TEXT | Yes |
| total_folios_crore | REAL | No |
| equity_folios_crore | REAL | No |
| debt_folios_crore | REAL | No |
| hybrid_folios_crore | REAL | No |
| others_folios_crore | REAL | No |

## fact_performance

**Source:** 07_scheme_performance.csv

**Records:** 40

| Column | Data Type | Primary Key |
|---|---|---|
| amfi_code | TEXT | Yes |
| scheme_name | TEXT | No |
| fund_house | TEXT | No |
| category | TEXT | No |
| plan | TEXT | No |
| return_1yr_pct | REAL | No |
| return_3yr_pct | REAL | No |
| return_5yr_pct | REAL | No |
| benchmark_3yr_pct | REAL | No |
| alpha | REAL | No |
| beta | REAL | No |
| sharpe_ratio | REAL | No |
| sortino_ratio | REAL | No |
| std_dev_ann_pct | REAL | No |
| max_drawdown_pct | REAL | No |
| aum_crore | REAL | No |
| expense_ratio_pct | REAL | No |
| morningstar_rating | INTEGER | No |
| risk_grade | TEXT | No |
| negative_sharpe | INTEGER | No |

## fact_transactions

**Source:** 08_investor_transactions.csv

**Records:** 32778

| Column | Data Type | Primary Key |
|---|---|---|
| tx_id | INTEGER | Yes |
| investor_id | TEXT | No |
| transaction_date | TEXT | No |
| amfi_code | TEXT | No |
| transaction_type | TEXT | No |
| amount_inr | REAL | No |
| state | TEXT | No |
| city | TEXT | No |
| city_tier | TEXT | No |
| age_group | TEXT | No |
| gender | TEXT | No |
| annual_income_lakh | REAL | No |
| payment_mode | TEXT | No |
| kyc_status | TEXT | No |

## fact_portfolio

**Source:** 09_portfolio_holdings.csv

**Records:** 322

| Column | Data Type | Primary Key |
|---|---|---|
| holding_id | INTEGER | Yes |
| amfi_code | TEXT | No |
| stock_symbol | TEXT | No |
| stock_name | TEXT | No |
| sector | TEXT | No |
| weight_pct | REAL | No |
| market_value_cr | REAL | No |
| current_price_inr | REAL | No |
| portfolio_date | TEXT | No |

## fact_benchmark

**Source:** 10_benchmark_indices.csv

**Records:** 8050

| Column | Data Type | Primary Key |
|---|---|---|
| date | TEXT | Yes |
| index_name | TEXT | Yes |
| close_value | REAL | No |

