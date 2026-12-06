"""
Final fixes:
1. Gebze: MANUAL_CPC bidding (fix field_mask)
2. Gebze + Marmara: Keyword bid'leri düşür (type_ filter olmadan)
3. Marmara: Keyword bid'leri 50 TL'ye çek
"""
import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
kw_service = client.get_service('AdGroupCriterionService')
campaign_service = client.get_service('CampaignService')

# ============================================================
# 1. GEBZE: MANUAL_CPC bidding switch
# ============================================================
print("=== GEBZE: MANUAL_CPC BIDDING ===")
cid = '8754671480'
campaign_id = '24538258041'

campaign_op = client.get_type('CampaignOperation')
camp = campaign_op.update
camp.resource_name = campaign_service.campaign_path(cid, campaign_id)
camp.manual_cpc.enhanced_cpc_enabled = False

# Field mask: only the leaf field
campaign_op.update_mask.CopyFrom(
    field_mask_pb2.FieldMask(paths=['manual_cpc.enhanced_cpc_enabled'])
)

try:
    response = campaign_service.mutate_campaigns(customer_id=cid, operations=[campaign_op])
    print(f"✅ Gebze bidding -> MANUAL_CPC (enhanced_cpc=False)")
except GoogleAdsException as ex:
    for error in ex.failure.errors:
        print(f"❌ {error.message}")

# ============================================================
# 2. GEBZE: Keyword bid'leri 45 TL yap (keyword_view kullan)
# ============================================================
print("\n=== GEBZE: KEYWORD BID'LERİ 45 TL ===")
q_gebze_kw = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
         ad_group_criterion.cpc_bid_micros, ad_group.id, ad_group_criterion.status
         FROM keyword_view
         WHERE campaign.id = {campaign_id}"""

kw_ops_gebze = []
for r in ga.search(customer_id=cid, query=q_gebze_kw):
    kw = r.ad_group_criterion
    if kw.status.name == 'ENABLED':
        # Set bid to 45 TL for all active keywords
        kw_op = client.get_type('AdGroupCriterionOperation')
        kw_update = kw_op.update
        kw_update.resource_name = f"customers/{cid}/adGroupCriteria/{r.ad_group.id}~{kw.criterion_id}"
        kw_update.cpc_bid_micros = 45_000_000
        kw_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        kw_ops_gebze.append(kw_op)

if kw_ops_gebze:
    try:
        resp = kw_service.mutate_ad_group_criteria(customer_id=cid, operations=kw_ops_gebze)
        print(f"✅ Gebze: {len(kw_ops_gebze)} keyword bid'i 45 TL'ye ayarlandı")
    except GoogleAdsException as ex:
        print(f"❌ Gebze KW bid hatası: {ex.failure.errors[0].message}")
else:
    print("KW bulunamadı")

# ============================================================
# 3. MARMARA: Keyword bid'leri 50 TL'ye çek
# ============================================================
print("\n=== MARMARA: KEYWORD BID'LERİ 50 TL ===")
cid_m = '5413577815'
camp_m = '24411438386'

q_marmara_kw = f"""SELECT ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
         ad_group_criterion.cpc_bid_micros, ad_group.id, ad_group_criterion.status
         FROM keyword_view
         WHERE campaign.id = {camp_m}"""

kw_ops_marmara = []
for r in ga.search(customer_id=cid_m, query=q_marmara_kw):
    kw = r.ad_group_criterion
    if kw.status.name == 'ENABLED' and kw.cpc_bid_micros > 50_000_000:
        kw_op = client.get_type('AdGroupCriterionOperation')
        kw_update = kw_op.update
        kw_update.resource_name = f"customers/{cid_m}/adGroupCriteria/{r.ad_group.id}~{kw.criterion_id}"
        kw_update.cpc_bid_micros = 50_000_000
        kw_op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['cpc_bid_micros']))
        kw_ops_marmara.append(kw_op)
        print(f"  KW '{kw.keyword.text}': {kw.cpc_bid_micros/1e6:.0f} TL -> 50 TL")

if kw_ops_marmara:
    try:
        resp = kw_service.mutate_ad_group_criteria(customer_id=cid_m, operations=kw_ops_marmara)
        print(f"✅ Marmara: {len(kw_ops_marmara)} keyword bid'i 50 TL'ye düşürüldü")
    except GoogleAdsException as ex:
        print(f"❌ Marmara KW bid hatası: {ex.failure.errors[0].message}")
else:
    print("Marmara keyword bid'leri zaten 50 TL veya altında (veya 0)")

print("\n✅ Tüm düzeltmeler tamamlandı.")
