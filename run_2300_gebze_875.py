import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

CID = '8754671480'
CAMP_ID = '24538258041'
AG_ID = '199567527782'

AD_IMAGE_RNS = [
    ('Klasik Arac (1x1)', 'customers/8754671480/assets/442815387842'),
    ('Klasik Arac (1.91x1)', 'customers/8754671480/assets/442815385301'),
    ('4x4 Pickup Kurtarma (1x1)', 'customers/8754671480/assets/442815387851'),
    ('7/24 Gece Ticari (1x1)', 'customers/8754671480/assets/442914862330'),
]
LOGO_RN = 'customers/8754671480/assets/442917940810'


def main():
    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')
    camp_asset_srv = client.get_service('CampaignAssetService')
    ag_asset_srv = client.get_service('AdGroupAssetService')
    camp_rn = f'customers/{CID}/campaigns/{CAMP_ID}'
    ag_rn = f'customers/{CID}/adGroups/{AG_ID}'

    print('=== 1. EXISTING CAMPAIGN IMAGE/LOGO ASSETS ===')
    q_existing = f"""
        SELECT campaign.id, asset.id, asset.name, campaign_asset.field_type, campaign_asset.status
        FROM campaign_asset
        WHERE campaign.id = {CAMP_ID}
          AND campaign_asset.field_type IN ('AD_IMAGE', 'BUSINESS_LOGO', 'BUSINESS_NAME')
          AND campaign_asset.status != 'REMOVED'
    """
    existing_keys = set()
    for r in ga.search(customer_id=CID, query=q_existing):
        k = (r.asset.resource_name, r.campaign_asset.field_type.name)
        existing_keys.add(k)
        print('  Existing:', r.asset.id, r.asset.name, r.campaign_asset.field_type.name, r.campaign_asset.status.name)

    print('\n=== 2. LINKING BUSINESS_LOGO (OLGUN OTOMOTIV) ===')
    if (LOGO_RN, 'BUSINESS_LOGO') in existing_keys:
        print('  Already linked!')
    else:
        try:
            op = client.get_type('CampaignAssetOperation')
            ca = op.create
            ca.campaign = camp_rn
            ca.asset = LOGO_RN
            ca.field_type = client.enums.AssetFieldTypeEnum.BUSINESS_LOGO
            res = camp_asset_srv.mutate_campaign_assets(customer_id=CID, operations=[op])
            print('  SUCCESS! Linked BUSINESS_LOGO:', res.results[0].resource_name)
        except Exception as e:
            print('  BUSINESS_LOGO FAILED:', getattr(e, 'failure', e))

    print('\n=== 3. LINKING 4 AD_IMAGE ASSETS (CAMPAIGN LEVEL) ===')
    img_ops = []
    for label, rn in AD_IMAGE_RNS:
        if (rn, 'AD_IMAGE') in existing_keys:
            print(f'  Already linked: {label}')
            continue
        op = client.get_type('CampaignAssetOperation')
        ca = op.create
        ca.campaign = camp_rn
        ca.asset = rn
        ca.field_type = client.enums.AssetFieldTypeEnum.AD_IMAGE
        img_ops.append(op)
    if img_ops:
        try:
            res = camp_asset_srv.mutate_campaign_assets(customer_id=CID, operations=img_ops)
            print(f'  SUCCESS! Linked {len(res.results)} AD_IMAGE assets to campaign:')
            for r in res.results:
                print('   ', r.resource_name)
        except Exception as e:
            print('  CAMPAIGN AD_IMAGE FAILED:', getattr(e, 'failure', e))
            print('  Trying AdGroup level fallback...')
            ag_ops = []
            for label, rn in AD_IMAGE_RNS:
                op = client.get_type('AdGroupAssetOperation')
                aga = op.create
                aga.ad_group = ag_rn
                aga.asset = rn
                aga.field_type = client.enums.AssetFieldTypeEnum.AD_IMAGE
                ag_ops.append(op)
            try:
                res2 = ag_asset_srv.mutate_ad_group_assets(customer_id=CID, operations=ag_ops)
                print(f'  SUCCESS! Linked {len(res2.results)} AD_IMAGE assets to AdGroup:')
                for r in res2.results:
                    print('   ', r.resource_name)
            except Exception as e2:
                print('  ADGROUP AD_IMAGE ALSO FAILED:', getattr(e2, 'failure', e2))

    print('\n=== 4. CAMPAIGN STATUS & TODAY PERFORMANCE (2026-11-25) ===')
    q_status = f"""
        SELECT campaign.id, campaign.name, campaign.status,
               campaign.serving_status, campaign.primary_status,
               campaign.primary_status_reasons
        FROM campaign
        WHERE campaign.id = {CAMP_ID}
    """
    for r in ga.search(customer_id=CID, query=q_status):
        reasons = [x.name for x in r.campaign.primary_status_reasons]
        print(f'  Status: {r.campaign.status.name} | Serving: {r.campaign.serving_status.name} | Primary: {r.campaign.primary_status.name} | Reasons: {reasons}')

    for period in ['TODAY', 'LAST_7_DAYS']:
        q_perf = f"""
            SELECT campaign.id, campaign.name,
                   metrics.impressions, metrics.clicks, metrics.cost_micros,
                   metrics.ctr, metrics.average_cpc, metrics.conversions
            FROM campaign
            WHERE campaign.id = {CAMP_ID}
              AND segments.date DURING {period}
        """
        rows = list(ga.search(customer_id=CID, query=q_perf))
        if not rows:
            print(f'  [{period}] No data rows')
        for r in rows:
            m = r.metrics
            print(f'  [{period}] Impr={m.impressions} | Clicks={m.clicks} | Cost={m.cost_micros/1e6:.2f} TL | CTR={m.ctr*100:.2f}% | AvgCPC={m.average_cpc/1e6:.2f} TL | Conv={m.conversions}')

    print('\n=== 5. TODAY SEARCH TERMS ===')
    q_st = f"""
        SELECT search_term_view.search_term, metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM search_term_view
        WHERE campaign.id = {CAMP_ID}
          AND segments.date DURING TODAY
        ORDER BY metrics.impressions DESC
        LIMIT 15
    """
    sts = list(ga.search(customer_id=CID, query=q_st))
    if not sts:
        print('  (No search terms today yet)')
    for r in sts:
        print(f'  "{r.search_term_view.search_term}" -> Impr={r.metrics.impressions}, Clicks={r.metrics.clicks}, Cost={r.metrics.cost_micros/1e6:.2f} TL')


if __name__ == '__main__':
    main()
