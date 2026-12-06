import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def pause_tuzla_ad_group():
    client = get_google_ads_client()
    cid = '5413577815'
    ag_id = '197490760250'
    
    ad_group_service = client.get_service('AdGroupService')
    op = client.get_type('AdGroupOperation')
    ag = op.update
    ag.resource_name = f'customers/{cid}/adGroups/{ag_id}'
    ag.status = client.enums.AdGroupStatusEnum.PAUSED
    op.update_mask.paths.append('status')

    req = client.get_type('MutateAdGroupsRequest')
    req.customer_id = cid
    req.operations.append(op)

    try:
        resp = ad_group_service.mutate_ad_groups(request=req)
        print(f"Tuzla ad group paused successfully: {resp.results[0].resource_name}")
    except Exception as e:
        print(f"Error pausing Tuzla ad group: {e}")

if __name__ == '__main__':
    pause_tuzla_ad_group()
