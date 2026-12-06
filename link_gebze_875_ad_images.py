import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

CID = '8754671480'
CAMP_ID = '24538258041'
AG_ID = '199567527782'

ASSET_RNS = [
    'customers/8754671480/assets/442815387842',  # Klasik Arac 1x1
    'customers/8754671480/assets/442815385301',  # Klasik Arac 1.91x1
    'customers/8754671480/assets/442815387851',  # 4x4 Pickup 1x1
    'customers/8754671480/assets/442914862330',  # Gece Ticari 1x1
]

def main():
    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')

    q = f"""
        SELECT campaign.id, campaign.name, campaign.advertising_channel_type,
               campaign.advertising_channel_sub_type, campaign.status
        FROM campaign WHERE campaign.id = {CAMP_ID}
    """
    for r in ga.search(customer_id=CID, query=q):
        print('Campaign:', r.campaign.id, r.campaign.name,
              r.campaign.advertising_channel_type.name,
              r.campaign.advertising_channel_sub_type.name,
              r.campaign.status.name)

    # Check if AdGroupAssetService accepts AD_IMAGE
    ag_asset_srv = client.get_service('AdGroupAssetService')
    ops = []
    for rn in ASSET_RNS:
        op = client.get_type('AdGroupAssetOperation')
        aga = op.create
        aga.ad_group = f'customers/{CID}/adGroups/{AG_ID}'
        aga.asset = rn
        aga.field_type = client.enums.AssetFieldTypeEnum.AD_IMAGE
        ops.append(op)
    try:
        resp = ag_asset_srv.mutate_ad_group_assets(customer_id=CID, operations=ops)
        print(f'SUCCESS via AdGroupAssetService! Linked {len(resp.results)} AD_IMAGE assets:')
        for r in resp.results:
            print(' ', r.resource_name)
    except Exception as e:
        print('AdGroupAssetService error:', e)

if __name__ == '__main__':
    main()
