import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def inspect():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'
    ga_service = client.get_service('GoogleAdsService')

    print("=== 1. KAMPANYA VE GÜNLÜK PERFORMANS (17-23 KASIM) ===")
    query_camp = f"""
        SELECT segments.date, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions, metrics.average_cpc
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-17' AND segments.date <= '2026-11-23'
        ORDER BY segments.date DESC
    """
    for r in ga_service.search(customer_id=cid, query=query_camp):
        cpc = (r.metrics.average_cpc / 1e6) if r.metrics.clicks > 0 else 0
        cost = r.metrics.cost_micros / 1e6
        print(f"Tarih: {r.segments.date} | Gösterim: {r.metrics.impressions} | Tık: {r.metrics.clicks} | TBM: {cpc:.2f} TL | Harcama: {cost:.2f} TL | Dönüşüm: {r.metrics.conversions}")

    print("\n=== 2. REKLAM GRUBU PERFORMANSI (17-23 KASIM) ===")
    query_ag = f"""
        SELECT ad_group.id, ad_group.name, ad_group.status,
               metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
        FROM ad_group
        WHERE campaign.id = {camp_id}
    """
    # Note: Metrics will be pulled across date range
    query_ag_metrics = f"""
        SELECT ad_group.id, ad_group.name, ad_group.status,
               metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
        FROM ad_group
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-17' AND segments.date <= '2026-11-23'
    """
    ag_data = {}
    for r in ga_service.search(customer_id=cid, query=query_ag):
        ag_data[r.ad_group.id] = {
            'name': r.ad_group.name,
            'status': r.ad_group.status.name,
            'impressions': 0,
            'clicks': 0,
            'cost': 0.0,
            'conversions': 0
        }
    for r in ga_service.search(customer_id=cid, query=query_ag_metrics):
        if r.ad_group.id in ag_data:
            ag_data[r.ad_group.id]['impressions'] += r.metrics.impressions
            ag_data[r.ad_group.id]['clicks'] += r.metrics.clicks
            ag_data[r.ad_group.id]['cost'] += (r.metrics.cost_micros / 1e6)
            ag_data[r.ad_group.id]['conversions'] += r.metrics.conversions

    for ag_id, d in ag_data.items():
        print(f"Grup: {d['name']} (ID: {ag_id}) | Durum: {d['status']} | Gösterim: {d['impressions']} | Tık: {d['clicks']} | Harcama: {d['cost']:.2f} TL | Dönüşüm: {d['conversions']}")

    print("\n=== 3. REKLAMLARIN DURUMU VE REKLAM GÜCÜ ===")
    query_ads = f"""
        SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.ad_strength, ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.review_status
        FROM ad_group_ad
        WHERE campaign.id = {camp_id}
    """
    for r in ga_service.search(customer_id=cid, query=query_ads):
        print(f"Grup: {r.ad_group.name} | Reklam ID: {r.ad_group_ad.ad.id} | Durum: {r.ad_group_ad.status.name} | Güç: {r.ad_group_ad.ad_strength.name} | Onay: {r.ad_group_ad.policy_summary.approval_status.name} ({r.ad_group_ad.policy_summary.review_status.name})")

    print("\n=== 4. ANAHTAR KELİMELER VE KALİTE PUANLARI (QUALITY SCORE) ===")
    query_kw = f"""
        SELECT ad_group.name, ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type, ad_group_criterion.status,
               ad_group_criterion.quality_info.quality_score,
               ad_group_criterion.quality_info.search_predicted_ctr,
               ad_group_criterion.quality_info.creative_quality_score,
               ad_group_criterion.quality_info.post_click_quality_score
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id} AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = false
    """
    kw_qs = []
    for r in ga_service.search(customer_id=cid, query=query_kw):
        qs = r.ad_group_criterion.quality_info.quality_score
        exp_ctr = r.ad_group_criterion.quality_info.search_predicted_ctr.name
        creative = r.ad_group_criterion.quality_info.creative_quality_score.name
        landing = r.ad_group_criterion.quality_info.post_click_quality_score.name
        kw_qs.append({
            'ag': r.ad_group.name,
            'kw': r.ad_group_criterion.keyword.text,
            'match': r.ad_group_criterion.keyword.match_type.name,
            'status': r.ad_group_criterion.status.name,
            'qs': qs if qs is not None else 0,
            'exp_ctr': exp_ctr,
            'creative': creative,
            'landing': landing
        })

    # Tıklama alan kelimeleri de çekelim
    query_kw_perf = f"""
        SELECT ad_group_criterion.keyword.text, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
        FROM keyword_view
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-17' AND segments.date <= '2026-11-23'
    """
    kw_perf = {}
    for r in ga_service.search(customer_id=cid, query=query_kw_perf):
        kw_perf[r.ad_group_criterion.keyword.text] = {
            'imp': r.metrics.impressions,
            'clicks': r.metrics.clicks,
            'cost': r.metrics.cost_micros / 1e6,
            'conv': r.metrics.conversions
        }

    print(f"Toplam Pozitif Kelime Sayısı: {len(kw_qs)}")
    scored_kws = [k for k in kw_qs if k['qs'] > 0]
    unscored_kws = [k for k in kw_qs if k['qs'] == 0]
    print(f"Puanı Oluşan Kelimeler ({len(scored_kws)} adet):")
    for k in sorted(scored_kws, key=lambda x: x['qs'], reverse=True):
        perf = kw_perf.get(k['kw'], {'imp': 0, 'clicks': 0, 'cost': 0.0, 'conv': 0})
        print(f"  [{k['ag']}] {k['kw']} ({k['match']}) -> QS: {k['qs']}/10 | Tık: {perf['clicks']} | Beklenen TO: {k['exp_ctr']} | Reklam Uyumu: {k['creative']} | Sayfa Deneyimi: {k['landing']}")

    if unscored_kws:
        print(f"\nHenüz Yeterli Gösterim/Tıklama Almadığı İçin Puanı Hesaplanmayan Kelimeler: {len(unscored_kws)} adet (Google Ads en az birkaç yüz gösterim olmadan ' -- ' gösterir).")

    print("\n=== 5. GELEN ARAMA TERİMLERİ (SEARCH TERMS - 17-23 KASIM) ===")
    query_st = f"""
        SELECT search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
        FROM search_term_view
        WHERE segments.date >= '2026-11-17' AND segments.date <= '2026-11-23'
        ORDER BY metrics.clicks DESC
    """
    st_count = 0
    for r in ga_service.search(customer_id=cid, query=query_st):
        st_count += 1
        print(f"Arama: '{r.search_term_view.search_term}' | Gösterim: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Harcama: {r.metrics.cost_micros / 1e6:.2f} TL | Dönüşüm: {r.metrics.conversions}")
    if st_count == 0:
        print("17-23 Kasım arasında arama terimi kaydedilmemiş.")

    print("\n=== 6. GÖSTERİM PAYI VE KAYIP ORANLARI ===")
    query_is = f"""
        SELECT metrics.search_impression_share, metrics.search_budget_lost_impression_share, metrics.search_rank_lost_impression_share
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date >= '2026-11-17' AND segments.date <= '2026-11-23'
    """
    for r in ga_service.search(customer_id=cid, query=query_is):
        print(f"Gösterim Payı: {r.metrics.search_impression_share * 100:.1f}% | Bütçe Kaybı: {r.metrics.search_budget_lost_impression_share * 100:.1f}% | Sıralama Kaybı: {r.metrics.search_rank_lost_impression_share * 100:.1f}%")

if __name__ == '__main__':
    inspect()
