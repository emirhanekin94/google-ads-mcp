import io
import os
import sys
from PIL import Image

sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

UPLOAD_DIR = r'C:\Users\emirh\.gemini\antigravity\brain\23be6304-dd0a-4bba-83ff-e9faed6882de\.user_uploaded'
CID = '8754671480'
CAMP_ID = '24538258041'

SPECS = [
    # 1. Classic Mercedes FIRST (both 1:1 square and 1.91:1 landscape so it leads in all Search placements!)
    {
        'name': 'Gebze Cekici - Klasik Arac (1x1)',
        'file': 'media_1795617968948_04a4b51a.jpg',
        'box': (140, 0, 911, 771),
        'size': (1200, 1200),
    },
    {
        'name': 'Gebze Cekici - Klasik Arac (1.91x1)',
        'file': 'media_1795617968948_04a4b51a.jpg',
        'box': (0, 117, 1024, 653),
        'size': (1200, 628),
    },
    # 2. White 4x4 Pickup on Tow Truck
    {
        'name': 'Gebze Cekici - 4x4 Pickup Kurtarma (1x1)',
        'file': 'media_1795617917790_0380c5cb.jpg',
        'box': (145, 0, 911, 766),
        'size': (1200, 1200),
    },
    # 3. Night 7/24 Commercial Panelvan on Tow Truck
    {
        'name': 'Gebze Cekici - 7/24 Gece Ticari Cekici (1x1)',
        'file': 'media_1795617933649_6f41316b.jpg',
        'box': (45, 0, 816, 771),
        'size': (1200, 1200),
    },
]


def prep_jpeg_bytes(path, box, size):
    im = Image.open(path).convert('RGB')
    cropped = im.crop(box).resize(size, Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    cropped.save(buf, format='JPEG', quality=92, optimize=True)
    return buf.getvalue()


def main():
    client = get_google_ads_client()
    asset_srv = client.get_service('AssetService')
    camp_asset_srv = client.get_service('CampaignAssetService')
    camp_rn = f'customers/{CID}/campaigns/{CAMP_ID}'

    asset_ops = []
    for sp in SPECS:
        img_bytes = prep_jpeg_bytes(os.path.join(UPLOAD_DIR, sp['file']), sp['box'], sp['size'])
        op = client.get_type('AssetOperation')
        asset = op.create
        asset.name = sp['name']
        asset.type_ = client.enums.AssetTypeEnum.IMAGE
        asset.image_asset.data = img_bytes
        asset.image_asset.mime_type = client.enums.MimeTypeEnum.IMAGE_JPEG
        asset_ops.append(op)
        print(f"Prepared: {sp['name']} ({sp['size'][0]}x{sp['size'][1]}, {len(img_bytes)//1024} KB)")

    resp = asset_srv.mutate_assets(customer_id=CID, operations=asset_ops)
    created_rns = [r.resource_name for r in resp.results]
    print('\nCreated AD_IMAGE assets:')
    for rn, sp in zip(created_rns, SPECS):
        print(f"  {rn}  ({sp['name']})")

    link_ops = []
    for rn in created_rns:
        op = client.get_type('CampaignAssetOperation')
        ca = op.create
        ca.campaign = camp_rn
        ca.asset = rn
        ca.field_type = client.enums.AssetFieldTypeEnum.AD_IMAGE
        link_ops.append(op)

    link_resp = camp_asset_srv.mutate_campaign_assets(customer_id=CID, operations=link_ops)
    print(f'\nLinked {len(link_resp.results)} AD_IMAGE assets to campaign {CAMP_ID}:')
    for r in link_resp.results:
        print(' ', r.resource_name)


if __name__ == '__main__':
    main()
