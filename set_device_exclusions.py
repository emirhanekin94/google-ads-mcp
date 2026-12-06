import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def update_device_modifiers():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    camp_crit_service = client.get_service('CampaignCriterionService')

    # Desktop: 30000, Tablet: 30002
    devices = [
        {'id': 30000, 'name': 'DESKTOP'},
        {'id': 30002, 'name': 'TABLET'}
    ]

    operations = []
    for d in devices:
        op = client.get_type('CampaignCriterionOperation')
        cc = op.update
        cc.resource_name = f'customers/{cid}/campaignCriteria/{camp_id}~{d["id"]}'
        cc.bid_modifier = 0.0  # 0.0 means -100% in Google Ads API
        op.update_mask.paths.append('bid_modifier')
        operations.append(op)

    req = client.get_type('MutateCampaignCriteriaRequest')
    req.customer_id = cid
    req.operations.extend(operations)

    try:
        resp = camp_crit_service.mutate_campaign_criteria(request=req)
        print("Device bid modifiers successfully updated:")
        for res in resp.results:
            print(f"Updated: {res.resource_name}")
    except Exception as e:
        print(f"Error updating device modifiers: {e}")

if __name__ == '__main__':
    update_device_modifiers()
