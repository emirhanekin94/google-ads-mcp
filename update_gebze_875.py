import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def main():
    client = get_google_ads_client()
    cid = '8754671480'
    camp_id = '24538258041'
    camp_crit_srv = client.get_service('CampaignCriterionService')
    camp_srv = client.get_service('CampaignService')
    ga = client.get_service('GoogleAdsService')

    # 1. Desktop (30000) & Tablet (30002) -> bid_modifier = 0.0 (-100%)
    dev_ops = []
    for dev_id in (30000, 30002):
        op = client.get_type('CampaignCriterionOperation')
        cc = op.update
        cc.resource_name = f'customers/{cid}/campaignCriteria/{camp_id}~{dev_id}'
        cc.bid_modifier = 0.0
        op.update_mask.paths.append('bid_modifier')
        dev_ops.append(op)

    req_dev = client.get_type('MutateCampaignCriteriaRequest')
    req_dev.customer_id = cid
    req_dev.operations.extend(dev_ops)
    resp_dev = camp_crit_srv.mutate_campaign_criteria(request=req_dev)
    print('Cihazlar güncellendi:', [r.resource_name for r in resp_dev.results])

    # 2. Campaign Max CPC Ceiling -> 95 TL
    op_camp = client.get_type('CampaignOperation')
    c = op_camp.update
    c.resource_name = f'customers/{cid}/campaigns/{camp_id}'
    c.target_spend.cpc_bid_ceiling_micros = 95000000
    op_camp.update_mask.paths.append('target_spend.cpc_bid_ceiling_micros')

    req_camp = client.get_type('MutateCampaignsRequest')
    req_camp.customer_id = cid
    req_camp.operations.append(op_camp)
    resp_camp = camp_srv.mutate_campaigns(request=req_camp)
    print('TBM Tavanı güncellendi:', resp_camp.results[0].resource_name)

    # Verify
    for r in ga.search(customer_id=cid, query=f'SELECT campaign.target_spend.cpc_bid_ceiling_micros FROM campaign WHERE campaign.id = {camp_id}'):
        print('DOĞRULAMA TBM Tavanı:', r.campaign.target_spend.cpc_bid_ceiling_micros / 1e6, 'TL')
    q_dev = f"SELECT campaign_criterion.device.type, campaign_criterion.bid_modifier FROM campaign_criterion WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'DEVICE'"
    for r in ga.search(customer_id=cid, query=q_dev):
        cc = r.campaign_criterion
        has_mod = cc._pb.HasField('bid_modifier')
        print(f'DOĞRULAMA Cihaz: {cc.device.type_.name} | HasMod={has_mod} | Mod={cc.bid_modifier}')

if __name__ == '__main__':
    main()
