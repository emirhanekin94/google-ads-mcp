import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def deploy_ads_and_callouts():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    ag_id = '203854959529'
    
    # 1. Create Callout Assets and attach to Campaign
    asset_service = client.get_service('AssetService')
    camp_asset_service = client.get_service('CampaignAssetService')
    
    callouts = [
        '15 Dk\'da WhatsApp Fiyatı',
        'Ücretsiz Yerinde Keşif',
        'Ücretsiz 3D Mutfak Çizimi',
        'Atölyeden Doğrudan Satış',
        'Kredi Kartına 6 Taksit',
        '18mm Suya Dayanıklı MDF'
    ]
    
    asset_ops = []
    for c_text in callouts:
        op = client.get_type('AssetOperation')
        asset = op.create
        asset.name = f'Callout: {c_text}'
        asset.type_ = client.enums.AssetTypeEnum.CALLOUT
        asset.callout_asset.callout_text = c_text
        asset_ops.append(op)
        
    req_assets = client.get_type('MutateAssetsRequest')
    req_assets.customer_id = cid
    req_assets.operations.extend(asset_ops)
    
    resp_assets = asset_service.mutate_assets(request=req_assets)
    print(f"Created {len(resp_assets.results)} Callout Assets!")
    
    camp_asset_ops = []
    for res in resp_assets.results:
        op = client.get_type('CampaignAssetOperation')
        ca = op.create
        ca.campaign = f'customers/{cid}/campaigns/{camp_id}'
        ca.asset = res.resource_name
        ca.field_type = client.enums.AssetFieldTypeEnum.CALLOUT
        camp_asset_ops.append(op)
        
    req_ca = client.get_type('MutateCampaignAssetsRequest')
    req_ca.customer_id = cid
    req_ca.operations.extend(camp_asset_ops)
    
    resp_ca = camp_asset_service.mutate_campaign_assets(request=req_ca)
    print(f"Attached {len(resp_ca.results)} Callout Assets to Campaign {camp_id}!")
    
    # 2. Create the New High-Converting Responsive Search Ad
    ad_group_ad_service = client.get_service('AdGroupAdService')
    op_ad = client.get_type('AdGroupAdOperation')
    aga = op_ad.create
    aga.ad_group = f'customers/{cid}/adGroups/{ag_id}'
    aga.status = client.enums.AdGroupAdStatusEnum.ENABLED

    ad = aga.ad
    ad.final_urls.append('https://mutfakdolabiniz.com.tr/mutfak-dolaplari.html')

    def add_h(text, pin=None):
        h = client.get_type('AdTextAsset')
        h.text = text
        if pin:
            h.pinned_field = getattr(client.enums.ServedAssetFieldTypeEnum, pin)
        ad.responsive_search_ad.headlines.append(h)

    def add_d(text):
        d = client.get_type('AdTextAsset')
        d.text = text
        ad.responsive_search_ad.descriptions.append(d)

    # Headlines
    add_h('Mutfak Dolabı İmalatı', 'HEADLINE_1')
    add_h('Özel Ölçü Mutfak Dolabı', 'HEADLINE_1')
    add_h('İmalatçıdan Mutfak Dolabı', 'HEADLINE_1')

    add_h('WhatsApp\'tan 15 Dk\'da Fiyat', 'HEADLINE_2')
    add_h('Fotoğraf At 15 Dk\'da Fiyat Al', 'HEADLINE_2')
    add_h('WhatsApp\'tan Ölçü At Fiyat Al', 'HEADLINE_2')

    add_h('Ücretsiz 3D Çizim & Keşif', 'HEADLINE_3')
    add_h('Atölyeden Aracısız Satış', 'HEADLINE_3')
    add_h('Kredi Kartına 6 Taksit', 'HEADLINE_3')

    add_h('Lake, Akrilik & Membran')
    add_h('Mutfak Dolabı Fiyatları')
    add_h('18mm Suya Dayanıklı MDF')
    add_h('Dudullu Marangoz Atölyesi')
    add_h('İstanbul Geneli Ücretsiz Keşif')
    add_h('Özel Ölçü Atölye Fiyatı')

    # Descriptions
    add_d('Mutfağınızın fotoğrafını veya ölçüsünü iletin, 15 dakikada atölye maliyeti çıkaralım.')
    add_d('Aracı komisyonu olmadan doğrudan imalatçısından mutfak dolabı. Ücretsiz 3D tasarım.')
    add_d('Lake, Akrilik, Membran ve leke tutmaz Matplus modeller. Kredi kartına 6 taksit imkanı.')
    add_d('Özel ölçüye göre mutfak imalatı. Hemen arayın veya WhatsApp\'tan hızlı fiyat alın!')

    req_ad = client.get_type('MutateAdGroupAdsRequest')
    req_ad.customer_id = cid
    req_ad.operations.append(op_ad)

    resp_ad = ad_group_ad_service.mutate_ad_group_ads(request=req_ad)
    print(f"Created New High-Converting Ad: {resp_ad.results[0].resource_name}")

if __name__ == '__main__':
    deploy_ads_and_callouts()

