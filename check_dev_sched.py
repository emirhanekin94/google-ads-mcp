import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')

for name, cid, camp in [('GEBZE', '8754671480', '24538258041'), ('MARMARA', '5413577815', '24411438386')]:
    print(f"\n=== {name} ===")
    q = f"""SELECT campaign_criterion.criterion_id, campaign_criterion.device.type, campaign_criterion.bid_modifier
            FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type = 'DEVICE'"""
    for r in ga.search(customer_id=cid, query=q):
        cc = r.campaign_criterion
        print(f"  DEV {cc.device.type.name}: raw={cc.bid_modifier} has_mod={cc._pb.HasField('bid_modifier')}")

    q_s = f"""SELECT campaign_criterion.ad_schedule.day_of_week, campaign_criterion.ad_schedule.start_hour,
                     campaign_criterion.ad_schedule.end_hour, campaign_criterion.bid_modifier
              FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type = 'AD_SCHEDULE'"""
    for r in ga.search(customer_id=cid, query=q_s):
        s = r.campaign_criterion.ad_schedule
        print(f"  SCH {s.day_of_week.name} {s.start_hour:02d}-{s.end_hour:02d} mod={r.campaign_criterion.bid_modifier}")
