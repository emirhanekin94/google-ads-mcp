"""
Gebze kampanya bidding stratejisini TARGET_SPEND -> MANUAL_CPC olarak değiştir.
Max CPC: 45 TL (keyword seviyesinde)
"""
import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

client = get_google_ads_client()
campaign_service = client.get_service('CampaignService')
cid = '8754671480'
campaign_id = '24538258041'

# Update campaign bidding to MANUAL_CPC
campaign_op = client.get_type('CampaignOperation')
camp = campaign_op.update
camp.resource_name = campaign_service.campaign_path(cid, campaign_id)
camp.manual_cpc.enhanced_cpc_enabled = False

campaign_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['manual_cpc', 'manual_cpc.enhanced_cpc_enabled']))

try:
    response = campaign_service.mutate_campaigns(
        customer_id=cid, operations=[campaign_op]
    )
    print(f"✅ Bidding güncellendi -> MANUAL_CPC")
    print(f"   Resource: {response.results[0].resource_name}")
except GoogleAdsException as ex:
    print(f"❌ Hata: {ex}")
    for error in ex.failure.errors:
        print(f"  Code: {error.error_code}")
        print(f"  Message: {error.message}")

# Şimdi ad group default bid'ini 45 TL yap
print("\n--- AD GROUP DEFAULT BID AYARI ---")
ga = client.get_service('GoogleAdsService')
ag_service = client.get_service('AdGroupService')

q = f"""SELECT ad_group.id, ad_group.name, ad_group.cpc_bid_micros, ad_group.status
        FROM ad_group WHERE campaign.id = {campaign_id} AND ad_group.status = 'ENABLED'"""

for r in ga.search(customer_id=cid, query=q):
    ag = r.ad_group
    old_cpc = ag.cpc_bid_micros / 1e6
    print(f"AG {ag.id} '{ag.name}': mevcut CPC={old_cpc:.2f} TL")
    
    ag_op = client.get_type('AdGroupOperation')
    ag_update = ag_op.update
    ag_update.resource_name = ag_service.ad_group_path(cid, ag.id)
    ag_update.cpc_bid_micros = 45_000_000  # 45 TL
    ag_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
    
    try:
        resp = ag_service.mutate_ad_groups(customer_id=cid, operations=[ag_op])
        print(f"  ✅ {old_cpc:.2f} TL -> 45 TL")
    except GoogleAdsException as ex:
        print(f"  ❌ {ex.failure.errors[0].message}")

# Keyword seviyesinde de bid'leri güncelle
print("\n--- KEYWORD BID'LERİ GÜNCELLEME ---")
kw_service = client.get_service('AdGroupCriterionService')
q2 = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
         ad_group_criterion.cpc_bid_micros, ad_group.id
         FROM ad_group_criterion
         WHERE campaign.id = {campaign_id} AND ad_group_criterion.status = 'ENABLED'
         AND ad_group_criterion.type_ = 'KEYWORD'"""

kw_ops = []
for r in ga.search(customer_id=cid, query=q2):
    kw = r.ad_group_criterion
    if kw.cpc_bid_micros > 0 and kw.cpc_bid_micros > 45_000_000:
        kw_op = client.get_type('AdGroupCriterionOperation')
        kw_update = kw_op.update
        kw_update.resource_name = f"customers/{cid}/adGroupCriteria/{r.ad_group.id}~{kw.criterion_id}"
        kw_update.cpc_bid_micros = 45_000_000
        kw_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        kw_ops.append(kw_op)

if kw_ops:
    # Batch process
    batch_size = 500
    for i in range(0, len(kw_ops), batch_size):
        batch = kw_ops[i:i+batch_size]
        try:
            resp = kw_service.mutate_ad_group_criteria(customer_id=cid, operations=batch)
            print(f"✅ {len(batch)} keyword bid'i 45 TL'ye düşürüldü")
        except GoogleAdsException as ex:
            print(f"❌ KW bid hatası: {ex.failure.errors[0].message}")
else:
    print("Keyword bid'leri zaten 45 TL veya altında (veya CPC=0)")

print("\nGebze bidding düzeltme tamamlandı.")
