import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def deploy_assets():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    
    asset_service = client.get_service('AssetService')
    camp_asset_service = client.get_service('CampaignAssetService')

    print("=== 1. PROMOSYON VE SNIPPET ASSETLERİ OLUŞTURULUYOR ===")
    
    # A. Promotion Asset (%10 İndirim & 6 Taksit)
    op_promo = client.get_type('AssetOperation')
    asset_promo = op_promo.create
    asset_promo.name = 'Promosyon: %10 İndirim & 6 Taksit'
    asset_promo.type_ = client.enums.AssetTypeEnum.PROMOTION
    asset_promo.final_urls.append('https://mutfakdolabiniz.com.tr/mutfak-dolaplari.html')
    
    pa = asset_promo.promotion_asset
    pa.promotion_target = 'Mutfak Dolabı'
    pa.percent_off = 100000 # 10%
    pa.language_code = 'tr'
    pa.terms_and_conditions_text = 'Vade farksız 6 taksit imkanı'

    # B. Structured Snippet Asset (Modeller)
    op_snippet = client.get_type('AssetOperation')
    asset_snippet = op_snippet.create
    asset_snippet.name = 'Snippet: Mutfak Kapak Modelleri'
    asset_snippet.type_ = client.enums.AssetTypeEnum.STRUCTURED_SNIPPET
    
    ss = asset_snippet.structured_snippet_asset
    ss.header = 'Modeller'
    ss.values.extend(['Lake Mutfak', 'Akrilik Mutfak', 'Membran Mutfak', 'Matplus Mutfak', 'High Gloss'])

    req_assets = client.get_type('MutateAssetsRequest')
    req_assets.customer_id = cid
    req_assets.operations.extend([op_promo, op_snippet])

    resp_assets = asset_service.mutate_assets(request=req_assets)
    promo_res = resp_assets.results[0].resource_name
    snippet_res = resp_assets.results[1].resource_name
    print(f"Promosyon Asset oluşturuldu: {promo_res}")
    print(f"Snippet Asset oluşturuldu: {snippet_res}")

    print("\n=== 2. KAMPANYAYA BAĞLANIYOR ===")
    ca_promo = client.get_type('CampaignAssetOperation')
    ca_p = ca_promo.create
    ca_p.campaign = f'customers/{cid}/campaigns/{camp_id}'
    ca_p.asset = promo_res
    ca_p.field_type = client.enums.AssetFieldTypeEnum.PROMOTION

    ca_snippet = client.get_type('CampaignAssetOperation')
    ca_s = ca_snippet.create
    ca_s.campaign = f'customers/{cid}/campaigns/{camp_id}'
    ca_s.asset = snippet_res
    ca_s.field_type = client.enums.AssetFieldTypeEnum.STRUCTURED_SNIPPET

    req_ca = client.get_type('MutateCampaignAssetsRequest')
    req_ca.customer_id = cid
    req_ca.operations.extend([ca_promo, ca_snippet])

    resp_ca = camp_asset_service.mutate_campaign_assets(request=req_ca)
    for res in resp_ca.results:
        print(f"Kampanyaya bağlandı: {res.resource_name}")

    print("\nİŞLEMLER TAMAMLANDI!")

if __name__ == '__main__':
    deploy_assets()
