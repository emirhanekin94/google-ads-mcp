from server import get_google_ads_client

def audit_mutfak_part2():
    client = get_google_ads_client()
    ga_service = client.get_service("GoogleAdsService")
    cid = "3531125048"
    camp_id = "24364938919"
    
    print("\n=== 6. AKTİF ANAHTAR KELİMELER (KEYWORD_VIEW) ===")
    q_kw = f"""
        SELECT
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.status,
            metrics.clicks,
            metrics.cost_micros
        FROM keyword_view
        WHERE campaign.id = {camp_id} AND ad_group_criterion.status = 'ENABLED'
          AND segments.date DURING LAST_14_DAYS
        ORDER BY metrics.cost_micros DESC
        LIMIT 25
    """
    for r in ga_service.search(customer_id=cid, query=q_kw):
        cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0
        print(f"Kelime: '{r.ad_group_criterion.keyword.text}' ({r.ad_group_criterion.keyword.match_type.name}) | Tık: {r.metrics.clicks} | Harcama: {cost:.2f} TL")

    print("\n=== 7. NEGATİF KELİMELER ===")
    q_neg = f"""
        SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE
    """
    negs = list(ga_service.search(customer_id=cid, query=q_neg))
    print(f"Toplam Kampanya Negatifi: {len(negs)}")
    for r in negs[:25]:
        print(f"  - {r.campaign_criterion.keyword.text} ({r.campaign_criterion.keyword.match_type.name})")

    # Ad Group Negatives
    q_ag_neg = f"""
        SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id} AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.negative = TRUE
    """
    ag_negs = list(ga_service.search(customer_id=cid, query=q_ag_neg))
    print(f"Toplam Reklam Grubu Negatifi: {len(ag_negs)}")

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
            asset.call_asset.phone_number,
            asset.sitelink_asset.link_text,
            asset.callout_asset.callout_text
        FROM campaign_asset
        WHERE campaign.id = {camp_id} AND campaign_asset.status = 'ENABLED'
    """
    for r in ga_service.search(customer_id=cid, query=q_assets):
        detail = ""
        if r.asset.type_.name == "CALL":
            detail = f"Tel: {r.asset.call_asset.phone_number}"
        elif r.asset.type_.name == "SITELINK":
            detail = f"Sitelink: {r.asset.sitelink_asset.link_text}"
        elif r.asset.type_.name == "CALLOUT":
            detail = f"Callout: {r.asset.callout_asset.callout_text}"
        print(f"Asset: {r.asset.type_.name} ({r.campaign_asset.field_type.name}) -> {detail}")

if __name__ == "__main__":
    audit_mutfak_part2()

