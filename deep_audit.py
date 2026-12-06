import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def deep_audit():
    client = get_google_ads_client()
    ga_service = client.get_service("GoogleAdsService")
    cid = "3531125048"
    camp_id = "24364938919"

    print("\n=== 4. ASSET (UZANTI) TÜRLERİ KONTROLÜ ===")
    q_assets = f"""
        SELECT 
            campaign.id,
            campaign_asset.field_type,
            asset.id,
            asset.name,
            asset.type
        FROM campaign_asset
        WHERE campaign.id = {camp_id}
    """
    counts = {}
    for r in ga_service.search(customer_id=cid, query=q_assets):
        ft = r.campaign_asset.field_type.name
        counts[ft] = counts.get(ft, 0) + 1
    for ft, cnt in counts.items():
        print(f"Uzantı Türü: {ft} -> {cnt} adet aktif")

    has_image = "IMAGE" in counts
    print(f"Resim Uzantısı (Image Asset): {'VAR' if has_image else 'YOK (ÇOK BÜYÜK EKSİK!)'}")
    has_call = "CALL" in counts
    print(f"Telefon Uzantısı (Call Asset): {'VAR' if has_call else 'YOK'}")
    has_callout = "CALLOUT" in counts
    print(f"Açıklama Metni (Callout): {'VAR' if has_callout else 'YOK'} ({counts.get('CALLOUT', 0)} adet)")
    has_sitelink = "SITELINK" in counts
    print(f"Site Bağlantısı (Sitelink): {'VAR' if has_sitelink else 'YOK'} ({counts.get('SITELINK', 0)} adet)")

    print("\n=== 5. EN ÇOK HARCAYAN İLK 10 KELİME VE KALİTE PUANLARI ===")
    q_kw = f"""
        SELECT 
            campaign.id,
            ad_group.id,
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.quality_info.quality_score,
            ad_group_criterion.quality_info.search_predicted_ctr,
            ad_group_criterion.quality_info.creative_quality_score,
            ad_group_criterion.quality_info.post_click_quality_score,
            metrics.clicks,
            metrics.cost_micros
        FROM keyword_view
        WHERE campaign.id = {camp_id}
        AND segments.date DURING LAST_14_DAYS
        ORDER BY metrics.cost_micros DESC
        LIMIT 10
    """
    for r in ga_service.search(customer_id=cid, query=q_kw):
        c = r.ad_group_criterion
        qi = c.quality_info
        cost = r.metrics.cost_micros / 1_000_000
        qs = qi.quality_score if qi.quality_score else "Veri Yok"
        print(f"Kelime: [{c.keyword.text}] ({c.keyword.match_type.name}) | Tıklama: {r.metrics.clicks} | Harcama: {cost:.2f} TL | QS: {qs}")

if __name__ == '__main__':
    deep_audit()
