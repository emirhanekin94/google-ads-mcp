import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def inspect():
    client = get_google_ads_client()
    ga = client.get_service('GoogleAdsService')
    cid = '8754671480'

    print("=== 1. HESAP & FATURALANDIRMA DURUMU ===")
    try:
        for r in ga.search(customer_id=cid, query="SELECT customer.id, customer.descriptive_name, customer.status, customer.currency_code, customer.time_zone FROM customer"):
            c = r.customer
            print(f"Hesap: {c.descriptive_name} ({c.id}) | Durum: {c.status.name} | Para: {c.currency_code} | TZ: {c.time_zone}")
    except Exception as e:
        print("Customer query error:", e)
        return

    try:
        bs_list = list(ga.search(customer_id=cid, query="SELECT billing_setup.id, billing_setup.status, billing_setup.payments_account_info.payments_account_name FROM billing_setup"))
        if not bs_list:
            print("UYARI: billing_setup BULUNAMADI (Ödeme yöntemi tanımlı değil veya onaylanmamış)!")
        for r in bs_list:
            b = r.billing_setup
            print(f"Billing Setup: {b.id} | Durum: {b.status.name} | Profil: {b.payments_account_info.payments_account_name}")
    except Exception as e:
        print("Billing setup query note:", e)

    print("\n=== 2. KAMPANYALAR & METRİKLER ===")
    q_camp = """
        SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
               campaign.primary_status, campaign.primary_status_reasons,
               campaign.advertising_channel_type, campaign.bidding_strategy_type,
               campaign.target_spend.cpc_bid_ceiling_micros,
               campaign.maximize_conversions.target_cpa_micros,
               campaign.target_cpa.target_cpa_micros,
               campaign_budget.amount_micros, campaign_budget.status,
               metrics.impressions, metrics.clicks, metrics.cost_micros
        FROM campaign
        WHERE campaign.status != 'REMOVED'
    """
    camp_ids = []
    for r in ga.search(customer_id=cid, query=q_camp):
        c = r.campaign
        b = r.campaign_budget
        m = r.metrics
        camp_ids.append(c.id)
        reasons = [x.name for x in c.primary_status_reasons]
        ceiling = c.target_spend.cpc_bid_ceiling_micros / 1e6 if c.target_spend.cpc_bid_ceiling_micros else 0
        tcpa = (c.maximize_conversions.target_cpa_micros or c.target_cpa.target_cpa_micros) / 1e6
        print(f"Kampanya: {c.name} (ID: {c.id}) | Kanal: {c.advertising_channel_type.name}")
        print(f"  Status: {c.status.name} | Serving: {c.serving_status.name} | Primary: {c.primary_status.name} | Reasons: {reasons}")
        print(f"  Bütçe: {b.amount_micros/1e6:.2f} TL ({b.status.name}) | Teklif: {c.bidding_strategy_type.name} (Tavan TBM: {ceiling:.2f} TL, Hedef CPA: {tcpa:.2f} TL)")
        print(f"  Toplam Metrik -> Gösterim: {m.impressions} | Tık: {m.clicks} | Harcama: {m.cost_micros/1e6:.2f} TL")

    if not camp_ids:
        print("Aktif kampanya bulunamadı!")
        return

    print("\n=== 3. REKLAM GRUPLARI & REKLAMLAR (ONAY / POLİTİKA DURUMU) ===")
    q_ag = """
        SELECT campaign.name, ad_group.id, ad_group.name, ad_group.status, ad_group.cpc_bid_micros,
               metrics.impressions, metrics.clicks
        FROM ad_group
        WHERE campaign.status != 'REMOVED' AND ad_group.status != 'REMOVED'
    """
    for r in ga.search(customer_id=cid, query=q_ag):
        print(f"Grup: [{r.campaign.name}] {r.ad_group.name} (ID: {r.ad_group.id}) | Durum: {r.ad_group.status.name} | TBM: {r.ad_group.cpc_bid_micros/1e6:.2f} TL | Göst: {r.metrics.impressions} | Tık: {r.metrics.clicks}")

    q_ads = """
        SELECT ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.type, ad_group_ad.status,
               ad_group_ad.ad_strength, ad_group_ad.policy_summary.approval_status,
               ad_group_ad.policy_summary.review_status, ad_group_ad.policy_summary.policy_topic_entries,
               ad_group_ad.ad.final_urls
        FROM ad_group_ad
        WHERE campaign.status != 'REMOVED' AND ad_group.status != 'REMOVED' AND ad_group_ad.status != 'REMOVED'
    """
    for r in ga.search(customer_id=cid, query=q_ads):
        aga = r.ad_group_ad
        topics = [f"{p.topic} ({p.type_.name})" for p in aga.policy_summary.policy_topic_entries]
        print(f"Reklam: [{r.ad_group.name}] ID={aga.ad.id} ({aga.ad.type_.name}) | Durum: {aga.status.name} | Onay: {aga.policy_summary.approval_status.name} ({aga.policy_summary.review_status.name}) | Güç: {aga.ad_strength.name}")
        print(f"  URL: {list(aga.ad.final_urls)} | Politika Notları: {topics}")

    print("\n=== 4. ANAHTAR KELİMELER ===")
    q_kw = """
        SELECT ad_group.name, ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
               ad_group_criterion.status, ad_group_criterion.approval_status,
               ad_group_criterion.system_serving_status, ad_group_criterion.cpc_bid_micros,
               ad_group_criterion.negative
        FROM ad_group_criterion
        WHERE campaign.status != 'REMOVED' AND ad_group.status != 'REMOVED'
          AND ad_group_criterion.type = 'KEYWORD' AND ad_group_criterion.status = 'ENABLED'
    """
    kws = list(ga.search(customer_id=cid, query=q_kw))
    pos = [r for r in kws if not r.ad_group_criterion.negative]
    neg = [r for r in kws if r.ad_group_criterion.negative]
    print(f"Aktif Pozitif Kelime: {len(pos)} | Grup Negatifi: {len(neg)}")
    statuses = {}
    for r in pos:
        st = r.ad_group_criterion.system_serving_status.name
        statuses[st] = statuses.get(st, 0) + 1
    print("Serving Status Dağılımı:", statuses)
    for r in pos[:20]:
        c = r.ad_group_criterion
        print(f"  [{r.ad_group.name}] [{c.keyword.match_type.name}] {c.keyword.text} | Onay: {c.approval_status.name} | Serving: {c.system_serving_status.name} | Bid: {c.cpc_bid_micros/1e6:.2f}")

    print("\n=== 5. KONUM, CİHAZ, ZAMAN PLANI & KAMPANYA NEGATİFLERİ ===")
    q_crit = """
        SELECT campaign.name, campaign_criterion.type, campaign_criterion.negative,
               campaign_criterion.criterion_id, campaign_criterion.bid_modifier,
               campaign_criterion.device.type,
               campaign_criterion.location.geo_target_constant,
               campaign_criterion.proximity.radius, campaign_criterion.proximity.radius_units,
               campaign_criterion.proximity.geo_point.latitude_in_micro_degrees,
               campaign_criterion.proximity.geo_point.longitude_in_micro_degrees,
               campaign_criterion.ad_schedule.day_of_week,
               campaign_criterion.ad_schedule.start_hour, campaign_criterion.ad_schedule.end_hour,
               campaign_criterion.keyword.text
        FROM campaign_criterion
        WHERE campaign.status != 'REMOVED'
    """
    locs_pos, locs_neg, prox, devs, scheds, c_negs = [], [], [], [], [], []
    geo_ids = set()
    for r in ga.search(customer_id=cid, query=q_crit):
        cc = r.campaign_criterion
        t = cc.type_.name
        if t == 'LOCATION':
            geo_ids.add(str(cc.criterion_id))
            (locs_neg if cc.negative else locs_pos).append(cc.criterion_id)
        elif t == 'PROXIMITY':
            p = cc.proximity
            prox.append(f"({p.geo_point.latitude_in_micro_degrees/1e6:.4f}, {p.geo_point.longitude_in_micro_degrees/1e6:.4f}) r={p.radius}{p.radius_units.name}")
        elif t == 'DEVICE':
            devs.append(f"{cc.device.type_.name}: mod={cc.bid_modifier}")
        elif t == 'AD_SCHEDULE':
            s = cc.ad_schedule
            scheds.append(f"{s.day_of_week.name} {s.start_hour}-{s.end_hour} (mod={cc.bid_modifier})")
        elif t == 'KEYWORD' and cc.negative:
            c_negs.append(cc.keyword.text)

    geo_map = {}
    if geo_ids:
        q_g = f"SELECT geo_target_constant.id, geo_target_constant.name, geo_target_constant.target_type FROM geo_target_constant WHERE geo_target_constant.id IN ({','.join(geo_ids)})"
        for r in ga.search(customer_id=cid, query=q_g):
            geo_map[r.geo_target_constant.id] = f"{r.geo_target_constant.name} ({r.geo_target_constant.target_type})"

    print("Pozitif Konumlar:", [geo_map.get(i, i) for i in locs_pos])
    print("Negatif Konumlar:", [geo_map.get(i, i) for i in locs_neg])
    print("Yarıçap (Proximity):", prox)
    print("Cihazlar:", devs)
    print(f"Zaman Planı ({len(scheds)} aralık):", scheds[:7])
    print(f"Kampanya Negatifleri ({len(c_negs)} adet):", c_negs[:20])

if __name__ == '__main__':
    inspect()
