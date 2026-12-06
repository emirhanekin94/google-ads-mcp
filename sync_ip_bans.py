import json
import sys
import urllib.request

sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

CID = '8754671480'
CAMP_ID = '24538258041'
CAMP_RES = f'customers/{CID}/campaigns/{CAMP_ID}'
FRAUD_LOG_URL = 'https://gebzecekici.tr/.netlify/functions/fraud-log?token=gck_9f8e7d6c5b4a3210_gebze2026'


def sync_ip_bans():
    req = urllib.request.Request(FRAUD_LOG_URL, headers={'User-Agent': 'GebzeAdsGuard/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode('utf-8'))

    flagged_ips = data.get('flaggedIps', [])
    print(f"Takip edilen toplam IP: {data.get('totalTracked', 0)} | Supheli/Banlanacak IP: {len(flagged_ips)}")
    if not flagged_ips:
        print("Yeni banlanacak supheli IP yok.")
        return

    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')
    camp_crit_service = client.get_service('CampaignCriterionService')

    q = f"""
        SELECT campaign_criterion.ip_block.ip_address
        FROM campaign_criterion
        WHERE campaign.id = {CAMP_ID}
          AND campaign_criterion.type = 'IP_BLOCK'
          AND campaign_criterion.status != 'REMOVED'
    """
    existing_ips = {
        r.campaign_criterion.ip_block.ip_address
        for r in ga.search(customer_id=CID, query=q)
    }

    ops = []
    available_slots = max(0, 500 - len(existing_ips))
    for ip in flagged_ips:
        if ip in existing_ips:
            continue
        if len(ops) >= available_slots:
            print("UYARI: Kampanya 500 IP ban limitine ulasti!")
            break
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = CAMP_RES
        cc.negative = True
        cc.ip_block.ip_address = ip
        ops.append(op)

    if not ops:
        print("Tum supheli IP'ler zaten Google Ads'te engellenmis durumda.")
        return

    mut_req = client.get_type('MutateCampaignCriteriaRequest')
    mut_req.customer_id = CID
    mut_req.operations.extend(ops)
    mut_resp = camp_crit_service.mutate_campaign_criteria(request=mut_req)
    print(f"OK: {len(mut_resp.results)} yeni supheli IP Google Ads kampanyasindan tamamen engellendi!")


if __name__ == '__main__':
    sync_ip_bans()
