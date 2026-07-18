{{
    config(
        materialized='view',
        event_time='created_at'
    )
}}

WITH src_listings AS (
    SELECT * FROM {{ ref('src_listings') }}
)
SELECT listing_id,
listing_name,
listing_url,
room_type,
greatest(minimum_nights, 1) AS minimum_nights,
host_id,
replace(price_str, '$', '') :: number(10, 2) AS price,
created_at,
updated_at
FROM src_listings