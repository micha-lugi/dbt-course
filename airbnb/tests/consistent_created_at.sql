select f.listing_id, f.review_date, d.created_at
from {{ ref('fct_reviews') }} AS f
inner join {{ ref('dim_listings_cleansed') }} AS d on f.listing_id = d.listing_id
where f.review_date < d.created_at