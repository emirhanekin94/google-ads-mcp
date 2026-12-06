import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga_service = client.get_service('GoogleAdsService')
names = ['Sultanbeyli', 'Sancaktepe', 'Cekmekoy', 'Gebze', 'Cayirova']
for n in names:
    q = (
        "SELECT geo_target_constant.id, geo_target_constant.name, "
        "geo_target_constant.canonical_name, geo_target_constant.target_type "
        "FROM geo_target_constant "
        f"WHERE geo_target_constant.country_code = 'TR' AND geo_target_constant.name LIKE '%{n}%'"
    )
    for r in ga_service.search(customer_id='5413577815', query=q):
        g = r.geo_target_constant
        print(f"{g.id} | {g.name} | {g.canonical_name} | {g.target_type}")
