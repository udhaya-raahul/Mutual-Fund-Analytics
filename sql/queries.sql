-- Query 1: Top 5 schemes by AUM

SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;
-- Query 2: Monthly average NAV per scheme

SELECT
    amfi_code,
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY amfi_code, month
ORDER BY amfi_code, month;
-- Query 3: Annual SIP inflow growth

WITH yearly AS (
    SELECT
        strftime('%Y', month) AS year,
        SUM(sip_inflow_crore) AS total_sip
    FROM fact_sip_industry
    GROUP BY year
)
SELECT
    year,
    total_sip,
    ROUND(
        (total_sip / LAG(total_sip)
        OVER (ORDER BY year) - 1) * 100, 2
    ) AS yoy_growth_pct
FROM yearly
ORDER BY year;
-- Query 4: State-wise transactions

SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount,
    ROUND(AVG(amount_inr), 2) AS average_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;
-- Query 5: Low expense ratio funds

SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;
-- Query 6: Top risk-adjusted performers

SELECT
    scheme_name,
    fund_house,
    sharpe_ratio,
    return_3yr_pct
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 5;
-- Query 7: Transaction type analysis

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount,
    ROUND(AVG(amount_inr), 2) AS average_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;
-- Query 8: Age-wise SIP analysis

SELECT
    age_group,
    COUNT(*) AS total_sips,
    ROUND(AVG(amount_inr), 2) AS average_sip
FROM fact_transactions
WHERE transaction_type = 'SIP'
GROUP BY age_group
ORDER BY average_sip DESC;
-- Query 9: Category-wise performance

SELECT
    category,
    COUNT(*) AS total_funds,
    ROUND(AVG(return_3yr_pct), 2) AS avg_return,
    ROUND(AVG(sharpe_ratio), 2) AS avg_sharpe
FROM fact_performance
GROUP BY category
ORDER BY avg_return DESC;
-- Query 10: Benchmark outperformance

SELECT
    scheme_name,
    return_3yr_pct,
    benchmark_3yr_pct,
    ROUND(return_3yr_pct - benchmark_3yr_pct, 2)
        AS excess_return
FROM fact_performance
WHERE return_3yr_pct > benchmark_3yr_pct
ORDER BY excess_return DESC;