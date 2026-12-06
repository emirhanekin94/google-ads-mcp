import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')

accounts = {
    'GEBZE (8754671480)': ('8754671480', '24538258041'),
    'MARMARA (5413577815)': ('5413577815', '24411438386'),
}

for acc_name, (cid, camp_id) in accounts.items():
    print(f"\n{'='*60}\n{acc_name}\n{'='*60}")
    
    # Geo criteria only
    try:
        q = f"""SELECT campaign_criterion.criterion_id, 
                campaign_criterion.location.geo_target_constant,
                campaign_criterion.bid_modifier,
                campaign_criterion.negative,
                campaign.id
                FROM campaign_criterion
                WHERE campaign.id = {camp_id}"""
        for r in ga.search(customer_id=cid, query=q):
            cc = r.campaign_criterion
            loc = cc.location.geo_target_constant or ''
            if loc:
                print(f"GEO: CritID={cc.criterion_id} | Loc={loc} | Modifier={cc.bid_modifier} | Neg={cc.negative}")
    except Exception as e:
        print(f"Geo query error: {e}")

    # Marmara conversion actions + billing
    if 'MARMARA' in acc_name:
        print("\n--- DÖNÜŞÜM AKSIYONLARI ---")
        try:
            q2 = """SELECT conversion_action.id, conversion_action.name, conversion_action.status,
                    conversion_action.type_
                    FROM conversion_action"""
            for r in ga.search(customer_id=cid, query=q2):
                ca = r.conversion_action
                print(f"ID={ca.id} | {ca.name} | Status={ca.status.name} | Type={ca.type_.name}")
        except Exception as e:
            print(f"Conv error: {e}")

        print("\n--- FATURA DURUMU ---")
        try:
            q3 = "SELECT billing_setup.id, billing_setup.status FROM billing_setup"
            for r in ga.search(customer_id=cid, query=q3):
                bs = r.billing_setup
                print(f"Billing ID={bs.id} | Status={bs.status.name}")
        except Exception as e:
            print(f"Billing error: {e}")

        print("\n--- ARAMA TERİMLERİ (son 30 gün) ---")
        try:
            q4 = f"""SELECT search_term_view.search_term, metrics.clicks, metrics.impressions,
                    metrics.conversions, metrics.cost_micros
                    FROM search_term_view
                    WHERE segments.date DURING LAST_30_DAYS AND campaign.id = {camp_id}
                    ORDER BY metrics.clicks DESC
                    LIMIT 20"""
            for r in ga.search(customer_id=cid, query=q4):
                st = r.search_term_view
                m = r.metrics
                print(f"'{st.search_term}' | Clicks={m.clicks} | Impr={m.impressions} | Conv={m.conversions} | Cost={m.cost_micros/1e6:.2f} TL")
        except Exception as e:
            print(f"Search terms error: {e}")

print("\nTamamlandi.")
