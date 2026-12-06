import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def main():
    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')
    cid = '5413577815'
    camp_id = '24411438386'

    print("=== 1. KAMPANYA GÜNLÜK PERFORMANS (22-25 KASIM) ===")
    q_c = f"""
        SELECT segments.date, metrics.impressions, metrics.clicks, metrics.cost_micros,
               metrics.conversions, metrics.all_conversions, metrics.average_cpc,
               metrics.search_impression_share, metrics.search_budget_lost_impression_share,
               metrics.search_rank_lost_impression_share
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-22' AND segments.date <= '2026-11-25'
        ORDER BY segments.date DESC
    """
    for r in ga.search(customer_id=cid, query=q_c):
        m = r.metrics
        print(f"{r.segments.date} | Göst: {m.impressions} | Tık: {m.clicks} | TBM: {m.average_cpc/1e6:.2f} | Harcama: {m.cost_micros/1e6:.2f} TL | Dön: {m.conversions} (Tüm: {m.all_conversions}) | IS: {m.search_impression_share*100:.1f}% | BudLost: {m.search_budget_lost_impression_share*100:.1f}% | RankLost: {m.search_rank_lost_impression_share*100:.1f}%")

    print("\n=== 2. REKLAM GRUBU BAZLI PERFORMANS & KONUM PAYI (22-25 KASIM) ===")
    q_ag = f"""
        SELECT ad_group.id, ad_group.name, ad_group.status,
               metrics.impressions, metrics.clicks, metrics.cost_micros,
               metrics.conversions, metrics.all_conversions,
               metrics.search_impression_share, metrics.search_rank_lost_impression_share,
               metrics.top_impression_percentage, metrics.absolute_top_impression_percentage
        FROM ad_group
        WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED'
          AND segments.date >= '2026-11-22' AND segments.date <= '2026-11-25'
    """
    for r in ga.search(customer_id=cid, query=q_ag):
        m = r.metrics
        print(f"[{r.ad_group.name}] Göst: {m.impressions} | Tık: {m.clicks} | Harcama: {m.cost_micros/1e6:.2f} TL | Dön: {m.conversions} (Tüm: {m.all_conversions})")
        print(f"   IS: {m.search_impression_share*100:.1f}% | RankLost: {m.search_rank_lost_impression_share*100:.1f}% | Üst Sıra (Top%): {m.top_impression_percentage*100:.1f}% | 1. Sıra (AbsTop%): {m.absolute_top_impression_percentage*100:.1f}%")

    print("\n=== 3. KUZEY MARMARA REKLAM DURUMU & KELİME DETAYLARI ===")
    q_ad = """
        SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.ad_strength,
               ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.review_status
        FROM ad_group_ad
        WHERE ad_group.id = 202237913232 AND ad_group_ad.status = 'ENABLED'
    """
    for r in ga.search(customer_id=cid, query=q_ad):
        a = r.ad_group_ad
        print(f"KMO Reklam ID={a.ad.id} | Onay: {a.policy_summary.approval_status.name} ({a.policy_summary.review_status.name}) | Güç: {a.ad_strength.name}")

    q_kw = """
        SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
               ad_group_criterion.system_serving_status,
               ad_group_criterion.quality_info.quality_score,
               ad_group_criterion.position_estimates.first_page_cpc_micros,
               ad_group_criterion.position_estimates.top_of_page_cpc_micros,
               ad_group_criterion.position_estimates.first_position_cpc_micros
        FROM ad_group_criterion
        WHERE ad_group.id = 202237913232 AND ad_group_criterion.status = 'ENABLED'
          AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = false
    """
    kws = list(ga.search(customer_id=cid, query=q_kw))
    print(f"KMO Aktif Kelime: {len(kws)}")
    for r in kws:
        c = r.ad_group_criterion
        pe = c.position_estimates
        fp = pe.first_page_cpc_micros / 1e6 if pe.first_page_cpc_micros else 0
        tp = pe.top_of_page_cpc_micros / 1e6 if pe.top_of_page_cpc_micros else 0
        fpos = pe.first_position_cpc_micros / 1e6 if pe.first_position_cpc_micros else 0
        if c.system_serving_status.name == 'ELIGIBLE' or tp > 0 or fp > 0:
            print(f"  [{c.keyword.match_type.name}] {c.keyword.text} | {c.system_serving_status.name} | QS={c.quality_info.quality_score} | 1.Sayfa: {fp:.0f} TL | ÜstSıra: {tp:.0f} TL | 1.Sıra: {fpos:.0f} TL")

    print("\n=== 4. KUZEY MARMARA ARAMA TERİMLERİ (22-25 KASIM) ===")
    q_st = """
        SELECT ad_group.name, search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM search_term_view
        WHERE campaign.id = 24411438386 AND segments.date >= '2026-11-22' AND segments.date <= '2026-11-25'
        ORDER BY metrics.impressions DESC
    """
    for r in ga.search(customer_id=cid, query=q_st):
        if r.ad_group.name == 'kuzey marmara' or r.metrics.clicks > 0:
            print(f"  [{r.ad_group.name}] '{r.search_term_view.search_term}' | Göst: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Harcama: {r.metrics.cost_micros/1e6:.2f} TL")

    print("\n=== 5. KONUM / YARIÇAP BAZLI PERFORMANS (22-25 KASIM) ===")
    q_loc = f"""
        SELECT campaign_criterion.criterion_id, campaign_criterion.type,
               campaign_criterion.location.geo_target_constant,
               campaign_criterion.proximity.radius,
               metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM location_view
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-22' AND segments.date <= '2026-11-25'
    """
    try:
        for r in ga.search(customer_id=cid, query=q_loc):
            cc = r.campaign_criterion
            print(f"  Loc {cc.criterion_id} ({cc.type_.name}) | Göst: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Harcama: {r.metrics.cost_micros/1e6:.2f} TL")
    except Exception as e:
        print("  location_view note:", e)

if __name__ == '__main__':
    main()
