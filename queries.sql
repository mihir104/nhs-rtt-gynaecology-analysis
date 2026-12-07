-- NHS RTT Gynaecology analysis: SQL queries
-- Database: nhs_rtt.db, table: rtt (created by load_data.py)
-- Trusts: RKB = UHCW, RWE = Leicester, RXK = Sandwell & West Birmingham, R0A = Manchester
-- Specialty: C_502 = Gynaecology

-- 1. Check the load: rows per month
SELECT month, COUNT(*) AS rows_loaded
FROM rtt
GROUP BY month;

-- 2. Monthly trend for Gynaecology at the four trusts (used for the chart)
SELECT month, provider_code, total_pathways,
       ROUND(pct_within_18_weeks * 100, 1) AS pct_18wk
FROM rtt
WHERE specialty_code = 'C_502'
  AND provider_code IN ('RKB', 'RWE', 'RXK', 'R0A')
ORDER BY provider_code, month;

-- 3. April vs September comparison (waiting list size and % within 18 weeks)
SELECT provider_code,
       MAX(CASE WHEN month = '2026-04' THEN total_pathways END) AS apr_list,
       MAX(CASE WHEN month = '2026-09' THEN total_pathways END) AS sep_list,
       ROUND(MAX(CASE WHEN month = '2026-04' THEN pct_within_18_weeks END) * 100, 1) AS apr_pct,
       ROUND(MAX(CASE WHEN month = '2026-09' THEN pct_within_18_weeks END) * 100, 1) AS sep_pct
FROM rtt
WHERE specialty_code = 'C_502'
  AND provider_code IN ('RKB', 'RWE', 'RXK', 'R0A')
GROUP BY provider_code;
