import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def set_instagram_secondary():
    client = get_google_ads_client()
    cid = '3531125048'
    conversion_action_id = '7899706273'
    
    conversion_action_service = client.get_service('ConversionActionService')
    op = client.get_type('ConversionActionOperation')
    ca = op.update
    ca.resource_name = f'customers/{cid}/conversionActions/{conversion_action_id}'
    ca.primary_for_goal = False
    op.update_mask.paths.append('primary_for_goal')

    req = client.get_type('MutateConversionActionsRequest')
    req.customer_id = cid
    req.operations.append(op)

    try:
        resp = conversion_action_service.mutate_conversion_actions(request=req)
        print("Success! Conversion action updated to secondary:")
        for res in resp.results:
            print(f"Updated resource: {res.resource_name}")
    except Exception as e:
        print(f"Error updating conversion action: {e}")

if __name__ == '__main__':
    set_instagram_secondary()
