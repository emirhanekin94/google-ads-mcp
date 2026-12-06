from server import get_google_ads_client

def audit():
    client = get_google_ads_client()
    ga_service = client.get_service('GoogleAdsService')
    
    # 1. Keywords in Tuzla, Pendik, Kurtkoy
    query_kw = """
        SELECT
            ad_group.name,
            ad_group_criterion.criterion_id,
            ad_group_criterion.keyword.text,
            ad_group_criterion.keyword.match_type,
            ad_group_criterion.status
        FROM ad_group_criterion
        WHERE campaign.id = 23138780865 
          AND ad_group_criterion.type = 'KEYWORD'
        ORDER BY ad_group.name, ad_group_criterion.status
    """
    print("=== TÜM REKLAM GRUPLARINDAKİ ANAHTAR KELİMELER ===")
    for r in ga_service.search(customer_id='2098446709', query=query_kw):
        st = r.ad_group_criterion.status.name
        mt = r.ad_group_criterion.keyword.match_type.name
        kw = r.ad_group_criterion.keyword.text
        ag = r.ad_group.name
        print(f"[{ag}] {st:8s} | {mt:7s} | {kw}")

    # 2. Ad Group level assets (sitelinks, callouts, etc. linked to Tuzla ad group)
    query_ag_assets = """
        SELECT
            ad_group.id,
            ad_group.name,
            asset.id,
            asset.name,
            asset.type,
            ad_group_asset.status,
            ad_group_asset.field_type
        FROM ad_group_asset
        WHERE ad_group.id = 191807321461
    """
    print("\n=== TUZLA REKLAM GRUBU SEVİYESİNDEKİ UZANTILAR (ASSETS) ===")
    count_ag_assets = 0
    for r in ga_service.search(customer_id='2098446709', query=query_ag_assets):
        count_ag_assets += 1
        print(f"Asset ID: {r.asset.id} | Type: {r.asset.type_.name} | Field: {r.ad_group_asset.field_type.name} | Status: {r.ad_group_asset.status.name}")
    if count_ag_assets == 0:
        print("Tuzla reklam grubu seviyesinde özel uzantı yok (Kampanya seviyesindeki uzantıları miras alıyor - Çok iyi!).")

    # 3. Campaign level assets
    query_camp_assets = """
        SELECT
            campaign.id,
            asset.id,
            asset.name,
            asset.type,
            campaign_asset.status,
            campaign_asset.field_type,
            asset.sitelink_asset.link_text,
            asset.sitelink_asset.description1,
            asset.call_asset.phone_number,
            asset.callout_asset.callout_text
        FROM campaign_asset
        WHERE campaign.id = 23138780865
          AND campaign_asset.status = 'ENABLED'
    """
    print("\n=== KAMPANYA SEVİYESİNDEKİ AKTİF UZANTILAR (ASSETS) ===")
    for r in ga_service.search(customer_id='2098446709', query=query_camp_assets):
        atype = r.asset.type_.name
        ftype = r.campaign_asset.field_type.name
        detail = ""
        if atype == "SITELINK":
            detail = f"Metin: {r.asset.sitelink_asset.link_text} | Açıklama: {r.asset.sitelink_asset.description1}"
        elif atype == "CALL":
            detail = f"Telefon: {r.asset.call_asset.phone_number}"
        elif atype == "CALLOUT":
            detail = f"Ek Açıklama: {r.asset.callout_asset.callout_text}"
        print(f"[{ftype}] {atype} (ID: {r.asset.id}) -> {detail}")

    # 4. Location targeting
    query_loc = """
        SELECT
            campaign_criterion.criterion_id,
            campaign_criterion.location.geo_target_constant,
            campaign_criterion.negative
        FROM campaign_criterion
        WHERE campaign.id = 23138780865
          AND campaign_criterion.type = 'LOCATION'
    """
    print("\n=== LOKASYON HEDEFLERİ ===")
    for r in ga_service.search(customer_id='2098446709', query=query_loc):
        geo = r.campaign_criterion.location.geo_target_constant
        neg = "NEGATİF" if r.campaign_criterion.negative else "HEDEF"
        print(f"Lokasyon Kriter: {geo} | {neg}")

if __name__ == "__main__":
    audit()
