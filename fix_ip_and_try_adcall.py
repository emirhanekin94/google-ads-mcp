import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
camp_crit_svc = c.get_service('CampaignCriterionService')
camp_svc = c.get_service('CampaignService')
conv_svc = c.get_service('ConversionActionService')

cid = '8754671480'
camp = '24538258041'

# 1. Block 178.233.152.80/32 (and check all fraud-log flagged IPs)
print("=== 1. IP ENGELLEME ===")
ip_cidr = '178.233.152.80/32'
q_ip = f"SELECT campaign_criterion.ip_block.ip_address FROM campaign_criterion WHERE campaign.id = {camp} AND campaign_criterion.type = 'IP_BLOCK'"
existing = {r.campaign_criterion.ip_block.ip_address for r in ga.search(customer_id=cid, query=q_ip)}
print("Mevcut engelli IPler:", existing)

if ip_cidr not in existing:
    op = c.get_type('CampaignCriterionOperation')
    cc = op.create
    cc.campaign = camp_svc.campaign_path(cid, camp)
    cc.negative = True
    cc.ip_block.ip_address = ip_cidr
    resp = camp_crit_svc.mutate_campaign_criteria(customer_id=cid, operations=[op])
    print(f"[OK] {ip_cidr} engellendi: {resp.results[0].resource_name}")
else:
    print(f"[SKIP] {ip_cidr} zaten engelli.")

# 2. Try creating AD_CALL conversion action via API v26
print("\n=== 2. AD_CALL CONVERSION DENEMESI ===")
try:
    conv_op = c.get_type('ConversionActionOperation')
    ca = conv_op.create
    ca.name = 'Reklamlardan Telefon Araması (20sn)'
    ca.type_ = c.enums.ConversionActionTypeEnum.AD_CALL
    ca.category = c.enums.ConversionActionCategoryEnum.PHONE_CALL_LEAD
    ca.status = c.enums.ConversionActionStatusEnum.ENABLED
    ca.primary_for_goal = True
    ca.phone_call_duration_seconds = 20
    ca.counting_type = c.enums.ConversionActionCountingTypeEnum.ONE_PER_CLICK
    resp = conv_svc.mutate_conversion_actions(customer_id=cid, operations=[conv_op])
    print(f"[OK] AD_CALL conversion olusturuldu: {resp.results[0].resource_name}")
except GoogleAdsException as ex:
    print("[API_ERR] AD_CALL olusturulamadi:")
    for err in ex.failure.errors:
        print(" ", err.error_code, "|", err.message)
except Exception as e:
    print("[ERR]", e)
