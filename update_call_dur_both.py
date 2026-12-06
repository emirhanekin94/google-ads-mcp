import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

c = get_google_ads_client()
ga = c.get_service('GoogleAdsService')
conv_svc = c.get_service('ConversionActionService')

# 1. Check all campaigns in 2098446709
print("=== 2098446709 TUM KAMPANYALAR ===")
q = "SELECT campaign.id, campaign.name, campaign.status FROM campaign WHERE campaign.status != 'REMOVED'"
for r in ga.search(customer_id='2098446709', query=q):
    print(f"  {r.campaign.id} | {r.campaign.name} | {r.campaign.status.name}")

# 2. Try updating phone_call_duration_seconds to 20 via API
targets = [
    ('2098446709', '7711097656', 'Reklamlardan sesli arama yapma (2)'),
    ('2098446709', '7912009391', 'Web Sitesi Ara Butonu Tıklama (0551 675 66 24)'),
    ('5413577815', '7869690876', 'Reklamlardan sesli arama yapma'),
]

for cid, ca_id, name in targets:
    op = c.get_type('ConversionActionOperation')
    ca = op.update
    ca.resource_name = conv_svc.conversion_action_path(cid, ca_id)
    ca.phone_call_duration_seconds = 20
    op.update_mask.CopyFrom(field_mask_pb2.FieldMask(paths=['phone_call_duration_seconds']))
    try:
        resp = conv_svc.mutate_conversion_actions(customer_id=cid, operations=[op])
        print(f"[OK] {cid} | {name} ({ca_id}) -> CallDur = 20s")
    except GoogleAdsException as ex:
        print(f"[API_ERR] {cid} | {name} ({ca_id}):")
        for err in ex.failure.errors:
            print("  ", err.error_code, err.message)

