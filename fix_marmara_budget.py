"""
Marmara kampanya bütçesini düşür: 1231 TL -> 500 TL/gün
Ad group default CPC'leri 50 TL'ye çek
"""
import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
budget_service = client.get_service('CampaignBudgetService')
cid = '5413577815'
campaign_id = '24411438386'

# 1. Bütçeyi 500 TL'ye düşür
budget_rn = 'customers/5413577815/campaignBudgets/15990806592'
print(f"Mevcut bütçe: 1231 TL -> Hedef: 500 TL")

budget_op = client.get_type('CampaignBudgetOperation')
budget = budget_op.update
budget.resource_name = budget_rn
budget.amount_micros = 500_000_000  # 500 TL
budget_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['amount_micros']))

try:
    response = budget_service.mutate_campaign_budgets(
        customer_id=cid, operations=[budget_op]
    )
    print(f"✅ Bütçe güncellendi: 1231 TL -> 500 TL/gün")
except GoogleAdsException as ex:
    print(f"❌ Bütçe hatası: {ex}")
    for error in ex.failure.errors:
        print(f"  {error.message}")

# 2. Aktif ad group CPC'lerini 50 TL'ye çek
print("\n--- AD GROUP DEFAULT BID'LER ---")
ag_service = client.get_service('AdGroupService')
q = f"""SELECT ad_group.id, ad_group.name, ad_group.cpc_bid_micros, ad_group.status
        FROM ad_group WHERE campaign.id = {campaign_id}"""

ag_ops = []
for r in ga.search(customer_id=cid, query=q):
    ag = r.ad_group
    cpc_tl = ag.cpc_bid_micros / 1e6
    status = ag.status.name
    print(f"AG {ag.id} '{ag.name}' [{status}]: CPC={cpc_tl:.2f} TL")
    
    if status == 'ENABLED' and ag.cpc_bid_micros > 50_000_000:
        ag_op = client.get_type('AdGroupOperation')
        ag_update = ag_op.update
        ag_update.resource_name = ag_service.ad_group_path(cid, ag.id)
        ag_update.cpc_bid_micros = 50_000_000  # 50 TL max
        ag_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        ag_ops.append(ag_op)
        print(f"  → {cpc_tl:.2f} TL -> 50 TL olarak kırpılacak")
    elif status == 'ENABLED':
        print(f"  ✓ OK (zaten 50 TL veya altı)")

if ag_ops:
    try:
        response = ag_service.mutate_ad_groups(customer_id=cid, operations=ag_ops)
        print(f"\n✅ {len(ag_ops)} ad group CPC'si 50 TL'ye düşürüldü")
    except GoogleAdsException as ex:
        print(f"❌ AG bid hatası: {ex}")
        for error in ex.failure.errors:
            print(f"  {error.message}")
else:
    print("\nTüm aktif ad group bid'leri zaten 50 TL veya altında.")

# 3. Keyword seviyesinde de 50 TL üstündekileri kır
print("\n--- KEYWORD BID'LERİ KONTROLÜ ---")
kw_service = client.get_service('AdGroupCriterionService')
q2 = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
         ad_group_criterion.cpc_bid_micros, ad_group.id, ad_group.status
         FROM ad_group_criterion
         WHERE campaign.id = {campaign_id} AND ad_group_criterion.status = 'ENABLED'
         AND ad_group_criterion.type_ = 'KEYWORD'"""

kw_ops = []
for r in ga.search(customer_id=cid, query=q2):
    kw = r.ad_group_criterion
    if kw.cpc_bid_micros > 50_000_000:
        kw_op = client.get_type('AdGroupCriterionOperation')
        kw_update = kw_op.update
        kw_update.resource_name = f"customers/{cid}/adGroupCriteria/{r.ad_group.id}~{kw.criterion_id}"
        kw_update.cpc_bid_micros = 50_000_000
        kw_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        kw_ops.append(kw_op)
        print(f"  KW '{kw.keyword.text}': {kw.cpc_bid_micros/1e6:.0f} TL -> 50 TL")

if kw_ops:
    try:
        resp = kw_service.mutate_ad_group_criteria(customer_id=cid, operations=kw_ops)
        print(f"✅ {len(kw_ops)} keyword bid'i 50 TL'ye düşürüldü")
    except GoogleAdsException as ex:
        print(f"❌ KW bid hatası: {ex.failure.errors[0].message}")
else:
    print("Keyword bid'leri zaten 50 TL veya altında.")

print("\nMarmara bütçe/bid düzeltme tamamlandı.")
