"""
Gebze (8754671480 / Camp 24538258041):
1. Target Spend CPC ceiling: 100 TL -> 145 TL
2. Daily budget: 300 TL -> 400 TL
3. Active Ad Groups & Keywords bid -> 145 TL
4. Sync any newly flagged IPs from fraud-log (including 5th IP)
"""
import sys, json, urllib.request
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.protobuf import field_mask_pb2

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
camp_svc = c.get_service('CampaignService')
bud_svc = c.get_service('CampaignBudgetService')
ag_svc = c.get_service('AdGroupService')
ag_crit_svc = c.get_service('AdGroupCriterionService')
camp_crit_svc = c.get_service('CampaignCriterionService')

cid = '8754671480'
camp_id = '24538258041'

# 1. Update Campaign Target Spend Ceiling -> 145 TL
camp_op = c.get_type('CampaignOperation')
camp_op.update.resource_name = camp_svc.campaign_path(cid, camp_id)
camp_op.update.target_spend.cpc_bid_ceiling_micros = 145_000_000
camp_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['target_spend.cpc_bid_ceiling_micros']))
camp_svc.mutate_campaigns(customer_id=cid, operations=[camp_op])
print("[OK] Kampanya TBM tavani -> 145 TL")

# 2. Update Daily Budget -> 400 TL
q_b = f"SELECT campaign_budget.resource_name, campaign_budget.amount_micros FROM campaign WHERE campaign.id = {camp_id}"
for r in ga.search(customer_id=cid, query=q_b):
    bud_rn = r.campaign_budget.resource_name
    old_b = r.campaign_budget.amount_micros / 1e6
    b_op = c.get_type('CampaignBudgetOperation')
    b_op.update.resource_name = bud_rn
    b_op.update.amount_micros = 400_000_000
    b_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['amount_micros']))
    bud_svc.mutate_campaign_budgets(customer_id=cid, operations=[b_op])
    print(f"[OK] Gunluk butce: {old_b:.0f} TL -> 400 TL")

# 3. Update active Ad Groups & Keywords bid -> 145 TL
q_ag = f"SELECT ad_group.id, ad_group.name FROM ad_group WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED'"
ag_ops = []
for r in ga.search(customer_id=cid, query=q_ag):
    op = c.get_type('AdGroupOperation')
    op.update.resource_name = ag_svc.ad_group_path(cid, r.ad_group.id)
    op.update.cpc_bid_micros = 145_000_000
    op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
    ag_ops.append(op)
if ag_ops:
    ag_svc.mutate_ad_groups(customer_id=cid, operations=ag_ops)
    print(f"[OK] {len(ag_ops)} aktif Ad Group bid -> 145 TL")

q_kw = f"SELECT ad_group.id, ad_group_criterion.criterion_id FROM keyword_view WHERE campaign.id = {camp_id} AND ad_group_criterion.status = 'ENABLED' AND ad_group_criterion.negative = FALSE"
kw_ops = []
for r in ga.search(customer_id=cid, query=q_kw):
    op = c.get_type('AdGroupCriterionOperation')
    op.update.resource_name = ag_crit_svc.ad_group_criterion_path(cid, r.ad_group.id, r.ad_group_criterion.criterion_id)
    op.update.cpc_bid_micros = 145_000_000
    op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
    kw_ops.append(op)
if kw_ops:
    ag_crit_svc.mutate_ad_group_criteria(customer_id=cid, operations=kw_ops)
    print(f"[OK] {len(kw_ops)} aktif keyword bid -> 145 TL")

# 4. Sync all flagged IPs from fraud-log
url = "https://gebzecekici.tr/.netlify/functions/fraud-log?token=gck_9f8e7d6c5b4a3210_gebze2026"
with urllib.request.urlopen(url, timeout=15) as resp:
    fl = json.loads(resp.read().decode('utf-8'))
flagged_ips = [f"{ip}/32" for ip in fl.get('flaggedIps', [])]

q_ip = f"SELECT campaign_criterion.ip_block.ip_address FROM campaign_criterion WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'IP_BLOCK'"
existing_ips = {r.campaign_criterion.ip_block.ip_address for r in ga.search(customer_id=cid, query=q_ip)}
new_ips = [ip for ip in flagged_ips if ip not in existing_ips]
if new_ips:
    ip_ops = []
    for ip in new_ips:
        op = c.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = camp_svc.campaign_path(cid, camp_id)
        cc.negative = True
        cc.ip_block.ip_address = ip
        ip_ops.append(op)
    camp_crit_svc.mutate_campaign_criteria(customer_id=cid, operations=ip_ops)
    print(f"[OK] Yeni engellenen IPler: {new_ips}")
else:
    print(f"[INFO] Tum flagged IPler zaten engelli ({len(existing_ips)} adet).")
