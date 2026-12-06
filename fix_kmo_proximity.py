import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def fix_kmo_proximity():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'
    camp_crit_service = client.get_service('CampaignCriterionService')

    # 1. Remove the 5 full districts we added earlier
    remove_geo_ids = [9235643, 9209316, 9217747, 9248328, 9056749]
    ops = []
    for gid in remove_geo_ids:
        op = client.get_type('CampaignCriterionOperation')
        op.remove = f'customers/{cid}/campaignCriteria/{camp_id}~{gid}'
        ops.append(op)

    # 2. Add 5 pinpoint highway-only Proximity (Radius) targets along Kuzey Marmara Otoyolu (O-7)
    # Coordinates sit directly on the KMO highway, avoiding downtown residential centers
    kmo_pins = [
        ('KMO Paşaköy-Mecidiye (Sancaktepe/Sultanbeyli Otoyol)', 41.0150, 29.2750, 2.5),
        ('KMO Hüseyinli-Ömerli (Çekmeköy Otoyol)', 41.0780, 29.2480, 3.0),
        ('KMO Kurnaköy-Balçık (Çayırova Kuzey Otoyol)', 40.9180, 29.3950, 3.0),
        ('KMO Gebze OSB Kuzey Hattı', 40.8815, 29.4850, 3.0),
        ('KMO Mermerciler Gişeleri Hattı', 40.8750, 29.5500, 2.5),
    ]

    for label, lat, lng, radius_km in kmo_pins:
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc.negative = False
        cc.proximity.geo_point.latitude_in_micro_degrees = int(round(lat * 1_000_000))
        cc.proximity.geo_point.longitude_in_micro_degrees = int(round(lng * 1_000_000))
        cc.proximity.radius = radius_km
        cc.proximity.radius_units = client.enums.ProximityRadiusUnitsEnum.KILOMETERS
        ops.append(op)

    req = client.get_type('MutateCampaignCriteriaRequest')
    req.customer_id = cid
    req.operations.extend(ops)
    resp = camp_crit_service.mutate_campaign_criteria(request=req)
    print(f"Başarılı! 5 tam ilçe kaldırıldı, {len(kmo_pins)} adet sadece KMO otoyol hattına nokta atışı yarıçap pini eklendi.")
    for r in resp.results:
        print(" ->", r.resource_name)

if __name__ == '__main__':
    fix_kmo_proximity()
