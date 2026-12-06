from server import get_google_ads_client
client = get_google_ads_client()
ga_service = client.get_service('GoogleAdsService')

query = """
    SELECT
        search_term_view.search_term,
        search_term_view.status,
        metrics.clicks,
        metrics.cost_micros
    FROM search_term_view
    WHERE segments.date DURING LAST_14_DAYS
    ORDER BY metrics.clicks DESC
    LIMIT 40
"""
print("=== SON 14 GÜNÜN EN ÇOK TIKLANAN ARAMA TERİMLERİ ===")
for r in ga_service.search(customer_id='3531125048', query=query):
    cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
    print(f"{r.search_term_view.search_term} ({r.search_term_view.status.name}) -> {r.metrics.clicks} tık, {cost:.2f} TL")

