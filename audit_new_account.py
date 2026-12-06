from server import get_google_ads_client
import json

def audit_account(customer_id="3531125048"):
    client = get_google_ads_client()
    ga_service = client.get_service("GoogleAdsService")
    
    print(f"=== HESAP BİLGİLERİ ({customer_id}) ===")
    query_acc = f"""
        SELECT
            customer.id,
            customer.descriptive_name,
            customer.currency_code,
            customer.time_zone,
            customer.status
        FROM customer
        WHERE customer.id = {customer_id}
    """
    for r in ga_service.search(customer_id=customer_id, query=query_acc):
        print(f"Hesap Adı: {r.customer.descriptive_name}")
        print(f"Para Birimi: {r.customer.currency_code}")
        print(f"Zaman Dilimi: {r.customer.time_zone}")
        print(f"Durum: {r.customer.status.name}")

    print("\n=== KAMPANYALAR VE PERFORMANS (SON 14 GÜN) ===")
    query_camp = f"""
        SELECT
            campaign.id,
            campaign.name,
            campaign.status,
            campaign.bidding_strategy_type,
            campaign_budget.amount_micros,
            metrics.impressions,
            metrics.clicks,
            metrics.cost_micros,
            metrics.conversions,
            metrics.search_impression_share
        FROM campaign
        WHERE segments.date DURING LAST_14_DAYS
    """
    try:
        for r in ga_service.search(customer_id=customer_id, query=query_camp):
            cost = r.metrics.cost_micros / 1_000_000 if r.metrics.cost_micros else 0.0
            budget = r.campaign_budget.amount_micros / 1_000_000 if r.campaign_budget.amount_micros else 0.0
            cpc = (cost / r.metrics.clicks) if r.metrics.clicks > 0 else 0.0
            sis = f"{r.metrics.search_impression_share * 100:.1f}%" if r.metrics.search_impression_share else "Veri yok"
            print(f"Kampanya: {r.campaign.name} (ID: {r.campaign.id})")
            print(f"  Durum: {r.campaign.status.name} | Strateji: {r.campaign.bidding_strategy_type.name}")
            print(f"  Günlük Bütçe: {budget:.2f} TL")
            print(f"  Gösterim: {r.metrics.impressions} | Tık: {r.metrics.clicks} | Ort. TBM: {cpc:.2f} TL")
            print(f"  Toplam Harcama: {cost:.2f} TL | Dönüşüm: {r.metrics.conversions} | Pazar Payı (SIS): {sis}")
    except Exception as e:
        print("Kampanya performans hatası:", e)

    # Kampanyaları çek (filtresiz)
    print("\n=== TÜM KAMPANYALAR (GENEL LİSTE) ===")
    query_all_camp = f"""
        SELECT
            campaign.id,
            campaign.name,
            campaign.status,
            campaign.bidding_strategy_type,
            campaign_budget.amount_micros
        FROM campaign
    """
    campaign_ids = []
    for r in ga_service.search(customer_id=customer_id, query=query_all_camp):
        budget = r.campaign_budget.amount_micros / 1_000_000 if r.campaign_budget.amount_micros else 0.0
        print(f"- {r.campaign.name} (ID: {r.campaign.id}) | {r.campaign.status.name} | {r.campaign.bidding_strategy_type.name} | Bütçe: {budget:.2f} TL")
        if r.campaign.status.name in ["ENABLED", "PAUSED"]:
            campaign_ids.append(r.campaign.id)

    return campaign_ids

if __name__ == "__main__":
    audit_account("3531125048")

