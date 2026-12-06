import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from google.protobuf import field_mask_pb2

client = get_google_ads_client()
ad_group_ad_service = client.get_service('AdGroupAdService')
cid = '3531125048'
ad_id = 828149233164
ag_id = 203854959529

op = client.get_type('AdGroupAdOperation')
aga = op.update
aga.resource_name = f'customers/{cid}/adGroupAds/{ag_id}~{ad_id}'

# In Google Ads, responsive search ads are usually created or replaced, or updated via AdGroupAdService
# Let's check validate_only for creating a new RSA vs updating
print("Testing AdGroupAdOperation...")

