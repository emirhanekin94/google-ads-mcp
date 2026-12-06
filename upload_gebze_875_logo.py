import os
import sys

sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

CID = '8754671480'
CAMP_ID = '24538258041'
LOGO_PATH = r'C:\Users\emirh\.gemini\antigravity\brain\23be6304-dd0a-4bba-83ff-e9faed6882de\olgun_otomotiv_logo_1200.png'


def main():
    client = get_google_ads_client()
    asset_srv = client.get_service('AssetService')
    camp_asset_srv = client.get_service('CampaignAssetService')
    camp_rn = f'customers/{CID}/campaigns/{CAMP_ID}'

    with open(LOGO_PATH, 'rb') as f:
        logo_bytes = f.read()

    # 1. Upload logo asset to Asset Library
    op = client.get_type('AssetOperation')
    a = op.create
    a.name = 'Olgun Otomotiv Isletme Logosu (1200x1200)'
    a.type_ = client.enums.AssetTypeEnum.IMAGE
    a.image_asset.data = logo_bytes
    a.image_asset.file_size = len(logo_bytes)
    a.image_asset.mime_type = client.enums.MimeTypeEnum.IMAGE_PNG
    a.image_asset.full_size.width_pixels = 1200
    a.image_asset.full_size.height_pixels = 1200

    resp = asset_srv.mutate_assets(customer_id=CID, operations=[op])
    logo_rn = resp.results[0].resource_name
    print(f'Uploaded logo asset to Asset Library: {logo_rn} ({len(logo_bytes)//1024} KB)')

    # 2. Try linking as BUSINESS_LOGO to campaign
    try:
        op_link = client.get_type('CampaignAssetOperation')
        ca = op_link.create
        ca.campaign = camp_rn
        ca.asset = logo_rn
        ca.field_type = client.enums.AssetFieldTypeEnum.BUSINESS_LOGO
        link_resp = camp_asset_srv.mutate_campaign_assets(customer_id=CID, operations=[op_link])
        print('SUCCESS: Linked BUSINESS_LOGO to campaign:', link_resp.results[0].resource_name)
    except Exception as e:
        print('BUSINESS_LOGO link note (account verification/billing gate):', e)


if __name__ == '__main__':
    main()
