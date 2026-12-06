import sys, urllib.request
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def main():
    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')
    cid = '8754671480'
    camp_id = '24538258041'

    print("=== 1. KAMPANYA ANLIK DURUM & METRİKLER (BUGÜN 25 KASIM) ===")
    q_c = f"""
        SELECT campaign.status, campaign.serving_status, campaign.primary_status,
               campaign.primary_status_reasons, campaign.bidding_strategy_type,
               campaign.target_spend.cpc_bid_ceiling_micros,
               campaign.geo_target_type_setting.positive_geo_target_type,
               campaign_budget.amount_micros,
               metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.average_cpc,
               metrics.search_impression_share, metrics.search_rank_lost_impression_share,
               metrics.search_budget_lost_impression_share,
               metrics.top_impression_percentage, metrics.absolute_top_impression_percentage
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date = '2026-11-25'
    """
    for r in ga.search(customer_id=cid, query=q_c):
        c = r.campaign
        m = r.metrics
        print(f"Status: {c.status.name} | Serving: {c.serving_status.name} | Primary: {c.primary_status.name} | Reasons: {[x.name for x in c.primary_status_reasons]}")
        print(f"Bütçe: {r.campaign_budget.amount_micros/1e6:.2f} TL | Tavan TBM: {c.target_spend.cpc_bid_ceiling_micros/1e6:.2f} TL | GeoType: {c.geo_target_type_setting.positive_geo_target_type.name}")
        print(f"Bugün -> Göst: {m.impressions} | Tık: {m.clicks} | Harcama: {m.cost_micros/1e6:.2f} TL | Ort TBM: {m.average_cpc/1e6:.2f} TL")
        print(f"IS: {m.search_impression_share*100:.1f}% | BudLost: {m.search_budget_lost_impression_share*100:.1f}% | RankLost: {m.search_rank_lost_impression_share*100:.1f}% | Top%: {m.top_impression_percentage*100:.1f}% | AbsTop%: {m.absolute_top_impression_percentage*100:.1f}%")

    print("\n=== 2. SAATLİK KIRILIM (BUGÜN 25 KASIM) ===")
    q_h = f"""
        SELECT segments.hour, metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date = '2026-11-25'
        ORDER BY segments.hour ASC
    """
    for r in ga.search(customer_id=cid, query=q_h):
        print(f"  Saat {r.segments.hour:02d}:00 -> Göst: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Harcama: {r.metrics.cost_micros/1e6:.2f} TL")

    print("\n=== 3. ARAMA TERİMLERİ (BUGÜN 25 KASIM) ===")
    q_st = """
        SELECT search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM search_term_view
        WHERE segments.date = '2026-11-25'
        ORDER BY metrics.impressions DESC
    """
    for r in ga.search(customer_id=cid, query=q_st):
        print(f"  '{r.search_term_view.search_term}' -> Göst: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Harcama: {r.metrics.cost_micros/1e6:.2f} TL")

    print("\n=== 4. NEGATİF KELİME ÇAKIŞMA KONTROLÜ ===")
    q_neg = f"SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type FROM campaign_criterion WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE"
    negs = [(r.campaign_criterion.keyword.text.lower(), r.campaign_criterion.keyword.match_type.name) for r in ga.search(customer_id=cid, query=q_neg)]
    q_pos = f"SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type, ad_group_criterion.quality_info.quality_score FROM ad_group_criterion WHERE campaign.id = {camp_id} AND ad_group_criterion.status = 'ENABLED' AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = false"
    pos = list(ga.search(customer_id=cid, query=q_pos))
    conflicts = []
    for r in pos:
        pt = r.ad_group_criterion.keyword.text.lower()
        for nt, nmt in negs:
            if nt in pt.split() or (len(nt.split()) > 1 and nt in pt):
                conflicts.append((pt, nt, nmt))
    print(f"Toplam Negatif: {len(negs)} | Pozitif: {len(pos)} | Çakışma: {len(conflicts)}")
    for c in conflicts[:10]:
        print("  ÇAKIŞMA:", c)

    print("\n=== 5. AÇILIŞ SAYFASI HTTP KONTROLÜ ===")
    url = 'https://gebzecekici.tr/bolgeler/gebze-merkez-cekici.html'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=8) as r:
            print(f"{url} -> HTTP {r.status}")
    except Exception as e:
        print(f"{url} -> HATA: {e}")

    print("\n=== 6. TELEFON UZANTISI & ASSET DURUMU ===")
    q_a = f"SELECT campaign.id, campaign_asset.field_type, asset.policy_summary.approval_status FROM campaign_asset WHERE campaign.id = {camp_id}"
    counts = {}
    for r in ga.search(customer_id=cid, query=q_a):
        k = f"{r.campaign_asset.field_type.name}({r.asset.policy_summary.approval_status.name})"
        counts[k] = counts.get(k, 0) + 1
    print("Assetler:", counts)

if __name__ == '__main__':
    main()
