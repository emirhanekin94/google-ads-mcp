import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')

for name, cid, camp in [('GEBZE', '8754671480', '24538258041'), ('MARMARA', '5413577815', '24411438386')]:
    print(f"\n=== {name} ({cid}) NEGATIVES ===")
    q = f"""SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type
            FROM campaign_criterion
            WHERE campaign.id = {camp} AND campaign_criterion.negative = TRUE"""
    negs = []
    for r in ga.search(customer_id=cid, query=q):
        kw = r.campaign_criterion.keyword.text
        if kw:
            negs.append((kw, r.campaign_criterion.keyword.match_type.name))
    print(f"Count={len(negs)}:")
    print(negs)

    q_st = f"""SELECT search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
               FROM search_term_view
               WHERE segments.date DURING LAST_30_DAYS AND campaign.id = {camp}
               ORDER BY metrics.impressions DESC LIMIT 50"""
    print(f"\n=== {name} SEARCH TERMS (LAST 30 DAYS) ===")
    for r in ga.search(customer_id=cid, query=q_st):
        print(f"  {r.search_term_view.search_term!r} | impr={r.metrics.impressions} clk={r.metrics.clicks} cost={r.metrics.cost_micros/1e6:.1f} conv={r.metrics.conversions}")
