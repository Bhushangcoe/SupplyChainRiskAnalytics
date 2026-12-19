
-- ============================================
-- SUPPLY CHAIN RISK ANALYTICS
-- SQL BUSINESS ANALYSIS
-- ============================================


USE supply_chain_analytics;

-- ============================================
-- 01. COUNTRY-WISE SHIPMENT ANALYSIS
-- ============================================

SELECT
    country,
    COUNT(*) AS total_records,
    COUNT(DISTINCT asn_dn) AS total_asn_references,
    ROUND(SUM(line_item_value), 2) AS total_product_value,
    ROUND(AVG(line_item_value), 2) AS average_product_value
FROM shipments
GROUP BY country
ORDER BY total_asn_references DESC;


-- ============================================
-- 02. SHIPMENT MODE PERFORMANCE
-- ============================================

SELECT
    shipment_mode,
    COUNT(*) AS total_records,
    COUNT(DISTINCT asn_dn) AS total_asn_references,
    ROUND(SUM(freight_cost_usd), 2) AS total_freight_cost,
    ROUND(AVG(freight_cost_usd), 2) AS average_freight_cost,
    ROUND(AVG(DATEDIFF(
        delivered_to_client_date,
        scheduled_delivery_date
    )), 2) AS average_delivery_delay_days
FROM shipments
GROUP BY shipment_mode
ORDER BY total_records DESC;


-- ============================================
-- 03. VENDOR PERFORMANCE
-- ============================================

SELECT
    vendor,
    COUNT(*) AS total_records,
    COUNT(DISTINCT asn_dn) AS total_asn_references,
    ROUND(SUM(line_item_value), 2) AS total_product_value,
    ROUND(AVG(line_item_value), 2) AS average_product_value,
    ROUND(SUM(freight_cost_usd), 2) AS total_freight_cost
FROM shipments
GROUP BY vendor
ORDER BY total_product_value DESC
LIMIT 10;


-- ============================================
-- 04. COUNTRY-WISE DELIVERY PERFORMANCE
-- ============================================

SELECT
    country,
    COUNT(*) AS total_deliveries,
    SUM(CASE WHEN DATEDIFF(
        delivered_to_client_date,
        scheduled_delivery_date
    ) > 0 THEN 1 ELSE 0 END) AS late_deliveries,
    SUM(CASE WHEN DATEDIFF(
        delivered_to_client_date,
        scheduled_delivery_date
    ) = 0 THEN 1 ELSE 0 END) AS on_time_deliveries,
    ROUND(
        100.0 * SUM(CASE WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) > 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    ) AS late_delivery_percentage
FROM shipments
WHERE scheduled_delivery_date IS NOT NULL
  AND delivered_to_client_date IS NOT NULL
GROUP BY country
HAVING COUNT(*) >= 20
ORDER BY late_delivery_percentage DESC;


-- ============================================
-- 05. MONTHLY SHIPMENT TRENDS
-- ============================================

SELECT
    DATE_FORMAT(delivered_to_client_date, '%Y-%m') AS delivery_month,
    COUNT(*) AS total_deliveries,
    COUNT(DISTINCT asn_dn) AS total_asn_references,
    ROUND(SUM(line_item_value), 2) AS total_product_value
FROM shipments
WHERE delivered_to_client_date IS NOT NULL
GROUP BY DATE_FORMAT(delivered_to_client_date, '%Y-%m')
ORDER BY delivery_month;


-- ============================================
-- 06. PRODUCT GROUP ANALYSIS
-- ============================================

SELECT
    product_group,
    COUNT(*) AS total_records,
    SUM(line_item_quantity) AS total_quantity,
    ROUND(SUM(line_item_value), 2) AS total_product_value,
    ROUND(AVG(pack_price), 2) AS average_pack_price
FROM shipments
GROUP BY product_group
ORDER BY total_product_value DESC;


-- ============================================
-- 07. FREIGHT COST ANALYSIS
-- ============================================

SELECT
    country,
    shipment_mode,
    COUNT(*) AS total_records,
    COUNT(freight_cost_usd) AS records_with_freight_cost,
    ROUND(SUM(freight_cost_usd), 2) AS total_freight_cost,
    ROUND(AVG(freight_cost_usd), 2) AS average_freight_cost
FROM shipments
GROUP BY country, shipment_mode
ORDER BY total_freight_cost DESC;


-- ============================================
-- 08. DELIVERY STATUS ANALYSIS
-- ============================================

SELECT
    CASE
        WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) > 0 THEN 'Late'
        WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) = 0 THEN 'On Time'
        WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) < 0 THEN 'Early'
    END AS delivery_status,
    COUNT(*) AS total_records,
    ROUND(
        100.0 * COUNT(*) / (
            SELECT COUNT(*)
            FROM shipments
            WHERE scheduled_delivery_date IS NOT NULL
              AND delivered_to_client_date IS NOT NULL
        ), 2
    ) AS percentage
FROM shipments
WHERE scheduled_delivery_date IS NOT NULL
  AND delivered_to_client_date IS NOT NULL
GROUP BY delivery_status
ORDER BY total_records DESC;


-- ============================================
-- 09. MANUFACTURING SITE ANALYSIS
-- ============================================

SELECT
    manufacturing_site,
    COUNT(*) AS total_records,
    COUNT(DISTINCT country) AS countries_supplied,
    ROUND(SUM(line_item_quantity), 0) AS total_quantity,
    ROUND(SUM(line_item_value), 2) AS total_product_value
FROM shipments
GROUP BY manufacturing_site
ORDER BY total_records DESC
LIMIT 10;


-- ============================================
-- 10. HIGH-RISK SHIPMENT ANALYSIS
-- ============================================

SELECT
    id,
    country,
    vendor,
    shipment_mode,
    asn_dn,
    scheduled_delivery_date,
    delivered_to_client_date,
    DATEDIFF(
        delivered_to_client_date,
        scheduled_delivery_date
    ) AS delay_days,
    freight_cost_usd,
    line_item_value,
    CASE
        WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) > 0
        AND freight_cost_usd IS NOT NULL
        THEN 'Late Delivery - Freight Cost Present'
        WHEN DATEDIFF(
            delivered_to_client_date,
            scheduled_delivery_date
        ) > 0
        THEN 'Late Delivery'
        ELSE 'Other'
    END AS risk_category
FROM shipments
WHERE scheduled_delivery_date IS NOT NULL
  AND delivered_to_client_date IS NOT NULL
  AND DATEDIFF(
      delivered_to_client_date,
      scheduled_delivery_date
  ) > 0
ORDER BY freight_cost_usd DESC
LIMIT 100;
