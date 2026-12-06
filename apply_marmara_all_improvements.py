import io
import os
import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client
from PIL import Image, ImageOps

def make_image_bytes(src_path, size, fmt='JPEG'):
    with Image.open(src_path) as im:
        if fmt == 'JPEG':
            im = im.convert('RGB')
            out = ImageOps.fit(im, size, method=Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            out.save(buf, format='JPEG', quality=88, optimize=True)
            return buf.getvalue()
        else:
            im = im.convert('RGBA')
            # Fit inside square with dark navy padding so logo never gets cropped
            im.thumbnail((int(size[0] * 0.85), int(size[1] * 0.85)), Image.Resampling.LANCZOS)
            bg = Image.new('RGBA', size, (11, 15, 25, 255))
            offset = ((size[0] - im.width) // 2, (size[1] - im.height) // 2)
            bg.paste(im, offset, im)
            buf = io.BytesIO()
            bg.convert('RGB').save(buf, format='PNG', optimize=True)
            return buf.getvalue()

def run_all():
    client = get_google_ads_client()
    cid = '5413577815'
    camp_id = '24411438386'
    ga_service = client.get_service('GoogleAdsService')
    camp_crit_service = client.get_service('CampaignCriterionService')
    asset_service = client.get_service('AssetService')
    camp_asset_service = client.get_service('CampaignAssetService')
    ag_crit_service = client.get_service('AdGroupCriterionService')

    print("=== 1. TUZLA KONUM VE SITELINK ÇAKIŞMASI KALDIRILIYOR ===")
    # A. Tuzla pozitif konumunu kaldır (9210244)
    try:
        op_loc = client.get_type('CampaignCriterionOperation')
        op_loc.remove = f'customers/{cid}/campaignCriteria/{camp_id}~9210244'
        req_loc = client.get_type('MutateCampaignCriteriaRequest')
        req_loc.customer_id = cid
        req_loc.operations.append(op_loc)
        camp_crit_service.mutate_campaign_criteria(request=req_loc)
        print("Tuzla ilçesi (9210244) kampanya konum hedeflemesinden kaldırıldı.")
    except Exception as e:
        print("Tuzla konum kaldırma notu:", e)

    # B. Tuzla Oto Çekici sitelink'ini kaldır ve Sabiha Gökçen Çekici sitelink'i ekle
    try:
        op_rem_sl = client.get_type('CampaignAssetOperation')
        op_rem_sl.remove = f'customers/{cid}/campaignAssets/{camp_id}~434372402006~SITELINK'
        req_rem_sl = client.get_type('MutateCampaignAssetsRequest')
        req_rem_sl.customer_id = cid
        req_rem_sl.operations.append(op_rem_sl)
        camp_asset_service.mutate_campaign_assets(request=req_rem_sl)
        print("Tuzla Oto Çekici sitelink uzantısı kaldırıldı.")
    except Exception as e:
        print("Tuzla sitelink kaldırma notu:", e)

    try:
        op_new_sl = client.get_type('AssetOperation')
        a_sl = op_new_sl.create
        a_sl.name = 'Sitelink: Sabiha Gökçen Çekici'
        a_sl.type_ = client.enums.AssetTypeEnum.SITELINK
        a_sl.final_urls.append('https://marmaracekici.com/bolgeler/sabiha-gokcen-oto-cekici.html')
        a_sl.sitelink_asset.link_text = 'Sabiha Gökçen Çekici'
        a_sl.sitelink_asset.description1 = 'Havalimanı çevresi 7/24 oto çekici'
        a_sl.sitelink_asset.description2 = '10-15 dakikada acil konumda'

        req_a_sl = client.get_type('MutateAssetsRequest')
        req_a_sl.customer_id = cid
        req_a_sl.operations.append(op_new_sl)
        sl_res = asset_service.mutate_assets(request=req_a_sl).results[0].resource_name

        op_link_sl = client.get_type('CampaignAssetOperation')
        ca_sl = op_link_sl.create
        ca_sl.campaign = f'customers/{cid}/campaigns/{camp_id}'
        ca_sl.asset = sl_res
        ca_sl.field_type = client.enums.AssetFieldTypeEnum.SITELINK
        req_ca_sl = client.get_type('MutateCampaignAssetsRequest')
        req_ca_sl.customer_id = cid
        req_ca_sl.operations.append(op_link_sl)
        camp_asset_service.mutate_campaign_assets(request=req_ca_sl)
        print(f"Sabiha Gökçen Çekici sitelink eklendi ve bağlandı: {sl_res}")
    except Exception as e:
        print("Sabiha Gökçen sitelink ekleme hatası:", e)

    print("\n=== 2. GÖRSEL UZANTILARI (AD_IMAGE) VE LOGO (BUSINESS_LOGO) EKLENİYOR ===")
    img_dir = r'C:\Users\emirh\Desktop\iş\kuzeymarmara-cekici\images'
    ad_images = [
        ('Marmara Çekici Otoyol Kare', os.path.join(img_dir, 'otoyol-cekici.webp'), (1200, 1200), 'JPEG'),
        ('Marmara Çekici Filo Kare', os.path.join(img_dir, 'otomobil-cekici-1.webp'), (1200, 1200), 'JPEG'),
        ('Marmara Çekici Kapak Kare', os.path.join(img_dir, 'kapak-fotografi.webp'), (1200, 1200), 'JPEG'),
        ('Marmara Çekici Otoyol Yatay', os.path.join(img_dir, 'otoyol-cekici.webp'), (1200, 628), 'JPEG'),
    ]

    img_asset_ops = []
    for name, path, size, fmt in ad_images:
        data = make_image_bytes(path, size, fmt=fmt)
        op = client.get_type('AssetOperation')
        asset = op.create
        asset.name = name
        asset.type_ = client.enums.AssetTypeEnum.IMAGE
        asset.image_asset.data = data
        asset.image_asset.file_size = len(data)
        asset.image_asset.mime_type = client.enums.MimeTypeEnum.IMAGE_JPEG
        asset.image_asset.full_size.width_pixels = size[0]
        asset.image_asset.full_size.height_pixels = size[1]
        img_asset_ops.append(op)

    req_imgs = client.get_type('MutateAssetsRequest')
    req_imgs.customer_id = cid
    req_imgs.operations.extend(img_asset_ops)
    resp_imgs = asset_service.mutate_assets(request=req_imgs)
    print(f"{len(resp_imgs.results)} adet AD_IMAGE asset yüklendi.")

    ca_img_ops = []
    for res in resp_imgs.results:
        op = client.get_type('CampaignAssetOperation')
        ca = op.create
        ca.campaign = f'customers/{cid}/campaigns/{camp_id}'
        ca.asset = res.resource_name
        ca.field_type = client.enums.AssetFieldTypeEnum.AD_IMAGE
        ca_img_ops.append(op)
    req_ca_imgs = client.get_type('MutateCampaignAssetsRequest')
    req_ca_imgs.customer_id = cid
    req_ca_imgs.operations.extend(ca_img_ops)
    resp_ca_imgs = camp_asset_service.mutate_campaign_assets(request=req_ca_imgs)
    print(f"{len(resp_ca_imgs.results)} adet AD_IMAGE kampanyaya başarıyla bağlandı!")

    # BUSINESS_LOGO (ayrı blokta - reklamveren doğrulaması isteyebilir)
    try:
        logo_data = make_image_bytes(os.path.join(img_dir, 'logo.png'), (1200, 1200), fmt='PNG')
        op_logo = client.get_type('AssetOperation')
        a_logo = op_logo.create
        a_logo.name = 'Marmara Çekici İşletme Logosu'
        a_logo.type_ = client.enums.AssetTypeEnum.IMAGE
        a_logo.image_asset.data = logo_data
        a_logo.image_asset.file_size = len(logo_data)
        a_logo.image_asset.mime_type = client.enums.MimeTypeEnum.IMAGE_PNG
        a_logo.image_asset.full_size.width_pixels = 1200
        a_logo.image_asset.full_size.height_pixels = 1200

        req_logo = client.get_type('MutateAssetsRequest')
        req_logo.customer_id = cid
        req_logo.operations.append(op_logo)
        logo_res = asset_service.mutate_assets(request=req_logo).results[0].resource_name

        op_ca_logo = client.get_type('CampaignAssetOperation')
        ca_l = op_ca_logo.create
        ca_l.campaign = f'customers/{cid}/campaigns/{camp_id}'
        ca_l.asset = logo_res
        ca_l.field_type = client.enums.AssetFieldTypeEnum.BUSINESS_LOGO
        req_ca_logo = client.get_type('MutateCampaignAssetsRequest')
        req_ca_logo.customer_id = cid
        req_ca_logo.operations.append(op_ca_logo)
        camp_asset_service.mutate_campaign_assets(request=req_ca_logo)
        print(f"BUSINESS_LOGO başarıyla yüklendi ve kampanyaya bağlandı: {logo_res}")
    except Exception as e:
        print("BUSINESS_LOGO bağlama notu (reklamveren doğrulaması gerekebilir):", str(e)[:300])

    print("\n=== 3. RARELY_SERVED KELİMELER DURAKLATILIYOR & KISA ACİL KELİMELER EKLENİYOR ===")
    q_pos = f"""
        SELECT ad_group.id, ad_group.name, ad_group_criterion.resource_name,
               ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
               ad_group_criterion.system_serving_status
        FROM ad_group_criterion
        WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED'
          AND ad_group_criterion.status = 'ENABLED' AND ad_group_criterion.type = 'KEYWORD'
          AND ad_group_criterion.negative = false
    """
    existing_kws = set()
    pause_ops = []
    for r in ga_service.search(customer_id=cid, query=q_pos):
        ag_id = str(r.ad_group.id)
        existing_kws.add((ag_id, r.ad_group_criterion.keyword.text.lower(), r.ad_group_criterion.keyword.match_type.name))
        if r.ad_group_criterion.system_serving_status.name == 'RARELY_SERVED':
            op = client.get_type('AdGroupCriterionOperation')
            agc = op.update
            agc.resource_name = r.ad_group_criterion.resource_name
            agc.status = client.enums.AdGroupCriterionStatusEnum.PAUSED
            op.update_mask.paths.append('status')
            pause_ops.append(op)

    if pause_ops:
        req_pause = client.get_type('MutateAdGroupCriteriaRequest')
        req_pause.customer_id = cid
        req_pause.operations.extend(pause_ops)
        resp_pause = ag_crit_service.mutate_ad_group_criteria(request=req_pause)
        print(f"{len(resp_pause.results)} adet RARELY_SERVED (düşük arama hacimli) kelime duraklatıldı.")

    new_kws_by_ag = {
        '202237913232': [  # kuzey marmara
            'kmo çekici', 'kmo oto çekici', 'kmo oto kurtarma',
            'otoban çekici', 'otoyol çekici', 'otoyol oto çekici', 'otoyol yol yardım'
        ],
        '202984610395': [  # Kurtköy & Sabiha Gökçen
            'sabiha gökçen çekici', 'sabiha gökçen oto çekici', 'sabiha gökçen yol yardım',
            'viaport çekici', 'viaport oto çekici', 'kurtköy yol yardım',
            'kurtköy oto kurtarıcı', 'kurtköy acil çekici'
        ]
    }
    add_kw_ops = []
    for ag_id, texts in new_kws_by_ag.items():
        for txt in texts:
            for mt in ('EXACT', 'PHRASE'):
                if (ag_id, txt.lower(), mt) not in existing_kws:
                    op = client.get_type('AdGroupCriterionOperation')
                    agc = op.create
                    agc.ad_group = f'customers/{cid}/adGroups/{ag_id}'
                    agc.status = client.enums.AdGroupCriterionStatusEnum.ENABLED
                    agc.keyword.text = txt
                    agc.keyword.match_type = getattr(client.enums.KeywordMatchTypeEnum, mt)
                    add_kw_ops.append(op)

    if add_kw_ops:
        req_add = client.get_type('MutateAdGroupCriteriaRequest')
        req_add.customer_id = cid
        req_add.operations.extend(add_kw_ops)
        resp_add = ag_crit_service.mutate_ad_group_criteria(request=req_add)
        print(f"{len(resp_add.results)} adet yeni kısa/yüksek hacimli acil anahtar kelime eklendi!")
    else:
        print("Tüm yeni kısa anahtar kelimeler zaten mevcut.")

    print("\n=== 4. EKSİK SEKTÖR NEGATİF KELİMELERİ EKLENİYOR ===")
    q_neg = f"""
        SELECT campaign_criterion.keyword.text
        FROM campaign_criterion
        WHERE campaign.id = {camp_id} AND campaign_criterion.type = 'KEYWORD' AND campaign_criterion.negative = TRUE
    """
    existing_negs = {r.campaign_criterion.keyword.text.lower() for r in ga_service.search(customer_id=cid, query=q_neg)}
    sector_negs = [
        'lastikçi', 'mobil lastikçi', 'lastik tamiri', 'akü satışı',
        'çilingir', 'oto elektrik', 'elektrikçi', 'çekici oyunu', 'kurtarıcı oyunu'
    ]
    neg_ops = []
    for neg in sector_negs:
        if neg.lower() not in existing_negs:
            op = client.get_type('CampaignCriterionOperation')
            cc = op.create
            cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
            cc.negative = True
            cc.keyword.text = neg
            cc.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
            neg_ops.append(op)

    if neg_ops:
        req_neg = client.get_type('MutateCampaignCriteriaRequest')
        req_neg.customer_id = cid
        req_neg.operations.extend(neg_ops)
        resp_neg = camp_crit_service.mutate_campaign_criteria(request=req_neg)
        print(f"{len(resp_neg.results)} adet yeni sektör negatif kelimesi eklendi!")
    else:
        print("Tüm sektör negatif kelimeleri zaten mevcut.")

if __name__ == '__main__':
    run_all()
