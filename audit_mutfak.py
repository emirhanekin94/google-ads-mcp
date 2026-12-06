from server import get_google_ads_client
import json

def audit_mutfak():
    client = get_google_ads_client()
    ga_service = client.get_service("GoogleAdsService")
    cid = "3531125048"
    camp_id = "24364938919"
    
    print("=== 1. REKLAM GRUPLARI ===")
    q_ag = f"""
        SELECT ad_group.id, ad_group.name, ad_group.status, metrics.clicks, metrics.cost_micros
        FROM ad_group
        WHERE campaign.id = {camp_id}
    """
    for r in ga_service.search(customer_id=cid, query=q_ag):
        cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
        print(f"Ad Group: {r.ad_group.name} (ID: {r.ad_group.id}) | Status: {r.ad_group.status.name} | Clicks: {r.metrics.clicks} | Cost: {cost:.2f} TL")

    print("\n=== 2. REKLAMLAR VE HEDEF URL'LER ===")
    q_ads = f"""
        SELECT
            ad_group.name,
            ad_group_ad.ad.id,
            ad_group_ad.status,
            ad_group_ad.ad.final_urls,
            ad_group_ad.ad.responsive_search_ad.headlines,
            ad_group_ad.ad.responsive_search_ad.descriptions,
            ad_group_ad.ad.responsive_search_ad.path1,
            ad_group_ad.ad.responsive_search_ad.path2
        FROM ad_group_ad
        WHERE campaign.id = {camp_id} AND ad_group_ad.status != 'REMOVED'
    """
    for r in ga_service.search(customer_id=cid, query=q_ads):
        print(f"Grup: {r.ad_group.name} | Ad ID: {r.ad_group_ad.ad.id} | Status: {r.ad_group_ad.status.name}")
        print(f"  Final URLs: {r.ad_group_ad.ad.final_urls}")
        print(f"  Path: /{r.ad_group_ad.ad.responsive_search_ad.path1}/{r.ad_group_ad.ad.responsive_search_ad.path2}")
        print("  Headlines:")
        for h in r.ad_group_ad.ad.responsive_search_ad.headlines[:5]:
            print(f"    - {h.text}")
        print("  Descriptions:")
        for d in r.ad_group_ad.ad.responsive_search_ad.descriptions[:3]:
            print(f"    - {d.text}")

    print("\n=== 3. CİHAZ DAĞILIMI (SON 14 GÜN) ===")
    q_dev = f"""
        SELECT
            segments.device,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros,
            metrics.conversions
        FROM campaign
        WHERE campaign.id = {camp_id} AND segments.date DURING LAST_14_DAYS
    """
    for r in ga_service.search(customer_id=cid, query=q_dev):
        cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
        cpc = (cost / r.metrics.clicks) if r.metrics.clicks > 0 else 0
        print(f"Cihaz: {r.segments.device.name} | Gösterim: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Ort. TBM: {cpc:.2f} TL | Harcama: {cost:.2f} TL")

    print("\n=== 4. LOKASYON HEDEFLERİ VE AYARLARI ===")
    q_loc = f"""
        SELECT
            campaign_criterion.criterion_id,
            campaign_criterion.location.geo_target_constant,
            campaign_criterion.negative
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'LOCATION'
    """
    for r in ga_service.search(customer_id=cid, query=q_loc):
        geo = r.campaign_criterion.location.geo_target_constant
        neg = "NEGATİF" if r.campaign_criterion.negative else "HEDEF"
        print(f"Lokasyon: {geo} | {neg}")

    q_camp_settings = f"""
        SELECT
            campaign.geo_target_type_setting.positive_geo_target_type,
            campaign.geo_target_type_setting.negative_geo_target_type
        FROM campaign
        WHERE campaign.id = {camp_id}
    """
    for r in ga_service.search(customer_id=cid, query=q_camp_settings):
        pos_type = r.campaign.geo_target_type_setting.positive_geo_target_type.name
        print(f"Pozitif Lokasyon Türü: {pos_type} (PRESENCE_OR_INTEREST vs PRESENCE)")

    print("\n=== 5. EN ÇOK TIK VE HARCAMA ALAN İLK 20 ARAMA TERİMİ ===")
    q_terms = f"""
        SELECT
            search_term_view.search_term,
            search_term_view.status,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros
        FROM search_term_view
        WHERE segments.date DURING LAST_14_DAYS
        ORDER BY metrics.cost_micros DESC
        LIMIT 25
    """
    for r in ga_service.search(customer_id=cid, query=q_terms):
        cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
        print(f"Terim: '{r.search_term_view.search_term}' | Durum: {r.search_term_view.status.name} | Tık: {r.metrics.clicks} | Harcama: {cost:.2f} TL")

    print("\n=== 6. AKTİF ANAHTAR KELİMELER VE EŞLEME TÜRLERİ ===")
    q_kw = f"""
        SELECT
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.status,
            metrics.clicks,
            metrics.cost_micros
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id} AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.status = 'ENABLED'
        ORDER BY metrics.cost_micros DESC
        LIMIT 25
    """
    for r in ga_service.search(customer_id=cid, query=q_kw):
        cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
        print(f"Kelime: {r.ad_group_criterion.keyword.text} ({r.ad_group_criterion.keyword.match_type.name}) | Tık: {r.metrics.clicks} | Harcama: {cost:.2f} TL")

    print("\n=== 7. NEGATİF KELİMELER ===")
    q_neg = f"""
        SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE
    """
    negs = list(ga_service.search(customer_id=cid, query=q_neg))
    print(f"Toplam Kampanya Negatifi: {len(negs)}")
    for r in negs[:15]:
        print(f"  - {r.campaign_criterion.keyword.text} ({r.campaign_criterion.keyword.match_type.name})")

    print("\n=== 8. DÖNÜŞÜM İŞLEMLERİ (CONVERSION ACTIONS) ===")
    q_conv = f"""
        SELECT
            conversion_action.id,
            conversion_action.name,
            conversion_action.status,
            conversion_action.type,
            conversion_action.category
        FROM conversion_action
    """
    for r in ga_service.search(customer_id=cid, query=q_conv):
        print(f"Dönüşüm: {r.conversion_action.name} (ID: {r.conversion_action.id}) | Durum: {r.conversion_action.status.name} | Tür: {r.conversion_action.type_.name} | Kategori: {r.conversion_action.category.name}")

    print("\n=== 9. KAMPANYA UZANTILARI (ASSETS) ===")
    q_assets = f"""
        SELECT
            asset.id,
            asset.name,
            asset.type,
            campaign_asset.field_type,
            campaign_asset.status,
            asset.call_asset.phone_number
        FROM campaign_asset
        WHERE campaign.id = {camp_id} AND campaign_asset.status = 'ENABLED'
    """
    for r in ga_service.search(customer_id=cid, query=q_assets):
        detail = ""
        if r.asset.type_.name == "CALL":
            detail = f"Tel: {r.asset.call_asset.phone_number}"
        print(f"Asset: {r.asset.type_.name} ({r.campaign_asset.field_type.name}) -> {detail}")

if __name__ == "__main__":
    audit_mutfak()

