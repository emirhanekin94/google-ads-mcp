import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
camp_svc = client.get_service('CampaignService')
ag_svc = client.get_service('AdGroupService')
ag_crit_svc = client.get_service('AdGroupCriterionService')
camp_crit_svc = client.get_service('CampaignCriterionService')

def add_campaign_negatives(cid, camp_id, items):
    """items: list of (text, match_type_str 'EXACT' | 'PHRASE')"""
    q = f"""SELECT campaign_criterion.keyword.text, campaign_criterion.keyword.match_type
            FROM campaign_criterion
            WHERE campaign.id = {camp_id} AND campaign_criterion.negative = TRUE"""
    existing = set()
    for r in ga.search(customer_id=cid, query=q):
        if r.campaign_criterion.keyword.text:
            existing.add((r.campaign_criterion.keyword.text.lower(), r.campaign_criterion.keyword.match_type.name))

    ops = []
    match_enum = client.enums.KeywordMatchTypeEnum
    for text, mt in items:
        if (text.lower(), mt) in existing:
            print(f"  [SKIP] Zaten var: [{mt}] '{text}'")
            continue
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = camp_svc.campaign_path(cid, camp_id)
        cc.negative = True
        cc.keyword.text = text
        cc.keyword.match_type = getattr(match_enum, mt)
        ops.append(op)

    if ops:
        resp = camp_crit_svc.mutate_campaign_criteria(customer_id=cid, operations=ops)
        print(f"  [OK] {len(resp.results)} negatif keyword eklendi.")
    else:
        print("  [INFO] Eklenecek yeni negatif yok.")

# ==============================================================================
# 1. GEBZE (8754671480 / Camp 24538258041)
# ==============================================================================
print("=== 1. GEBZE TEKLIF DUZELTME ===")
gebze_cid = '8754671480'
gebze_camp = '24538258041'

# 1a. Campaign -> TARGET_SPEND + 100 TL ceiling
camp_op = client.get_type('CampaignOperation')
camp = camp_op.update
camp.resource_name = camp_svc.campaign_path(gebze_cid, gebze_camp)
camp.target_spend.cpc_bid_ceiling_micros = 100_000_000  # 100 TL
camp_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['target_spend.cpc_bid_ceiling_micros']))

resp = camp_svc.mutate_campaigns(customer_id=gebze_cid, operations=[camp_op])
print(f"  [OK] Kampanya stratejisi -> TARGET_SPEND (Tavan: 100 TL): {resp.results[0].resource_name}")

# 1b. Ad Group default CPC -> 100 TL (temizlik)
ag_op = client.get_type('AdGroupOperation')
ag = ag_op.update
ag.resource_name = ag_svc.ad_group_path(gebze_cid, '199567527782')
ag.cpc_bid_micros = 100_000_000
ag_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
ag_svc.mutate_ad_groups(customer_id=gebze_cid, operations=[ag_op])
print("  [OK] Ad Group default CPC -> 100 TL")

# 1c. Active keyword bids -> 100 TL (temizlik)
q_kw = f"""SELECT ad_group_criterion.criterion_id, ad_group.id, ad_group_criterion.cpc_bid_micros
           FROM keyword_view
           WHERE campaign.id = {gebze_camp} AND ad_group_criterion.status = 'ENABLED'"""
kw_ops = []
for r in ga.search(customer_id=gebze_cid, query=q_kw):
    if r.ad_group_criterion.cpc_bid_micros != 100_000_000:
        op = client.get_type('AdGroupCriterionOperation')
        op.update.resource_name = f"customers/{gebze_cid}/adGroupCriteria/{r.ad_group.id}~{r.ad_group_criterion.criterion_id}"
        op.update.cpc_bid_micros = 100_000_000
        op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        kw_ops.append(op)
if kw_ops:
    ag_crit_svc.mutate_ad_group_criteria(customer_id=gebze_cid, operations=kw_ops)
    print(f"  [OK] {len(kw_ops)} aktif keyword bid -> 100 TL")

print("\n=== 2. GEBZE RAKIP NEGATIFLERI ===")
gebze_negs = [
    ('akca', 'PHRASE'),
    ('akça', 'PHRASE'),
    ('güven oto', 'PHRASE'),
    ('guven oto', 'PHRASE'),
    ('turan oto', 'PHRASE'),
]
add_campaign_negatives(gebze_cid, gebze_camp, gebze_negs)

# ==============================================================================
# 2. MARMARA (5413577815 / Camp 24411438386)
# ==============================================================================
print("\n=== 3. MARMARA GENEL + RAKIP NEGATIFLERI ===")
marmara_cid = '5413577815'
marmara_camp = '24411438386'
marmara_negs = [
    ('oto çekici', 'EXACT'),
    ('oto cekici', 'EXACT'),
    ('oto kurtarma', 'EXACT'),
    ('çekici numarası', 'EXACT'),
    ('cekici numarasi', 'EXACT'),
    ('oto çekici numarası', 'EXACT'),
    ('fırat', 'PHRASE'),
    ('firat', 'PHRASE'),
]
add_campaign_negatives(marmara_cid, marmara_camp, marmara_negs)

print("\n=== 4. DOGRULAMA ===")
for name, cid, camp_id in [('GEBZE', gebze_cid, gebze_camp), ('MARMARA', marmara_cid, marmara_camp)]:
    q_v = f"""SELECT campaign.id, campaign.name, campaign.status, campaign.bidding_strategy_type,
                     campaign.target_spend.cpc_bid_ceiling_micros, campaign_budget.amount_micros
              FROM campaign WHERE campaign.id = {camp_id}"""
    for r in ga.search(customer_id=cid, query=q_v):
        c = r.campaign
        print(f"  {name}: status={c.status.name} strat={c.bidding_strategy_type.name} "
              f"ceiling={c.target_spend.cpc_bid_ceiling_micros/1e6:.0f}TL budget={r.campaign_budget.amount_micros/1e6:.0f}TL")
    q_nc = f"SELECT campaign_criterion.criterion_id FROM campaign_criterion WHERE campaign.id = {camp_id} AND campaign_criterion.negative = TRUE"
    neg_count = sum(1 for _ in ga.search(customer_id=cid, query=q_nc))
    print(f"  {name} toplam kampanya negatif kriter sayisi: {neg_count}")
