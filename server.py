import os
import sys
import json
from pathlib import Path
from typing import Optional, Dict, Any, List
from dotenv import load_dotenv

# .env dosyasını yükle
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

from mcp.server.mcpserver import MCPServer
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException
from google.protobuf import field_mask_pb2

# MCP Sunucusunu Başlat
mcp = MCPServer("google-ads-manager")

def get_google_ads_client(login_customer_id: Optional[str] = None) -> GoogleAdsClient:
    """Google Ads Client nesnesini .env ortam değişkenlerinden oluşturur."""
    client_id = os.getenv("GOOGLE_ADS_CLIENT_ID")
    client_secret = os.getenv("GOOGLE_ADS_CLIENT_SECRET")
    developer_token = os.getenv("GOOGLE_ADS_DEVELOPER_TOKEN")
    refresh_token = os.getenv("GOOGLE_ADS_REFRESH_TOKEN")
    default_login_id = os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID", "").replace("-", "").strip()

    if not all([client_id, client_secret, developer_token, refresh_token]):
        raise ValueError(
            "Eksik Google Ads kimlik bilgisi! Lütfen .env dosyasında "
            "GOOGLE_ADS_CLIENT_ID, GOOGLE_ADS_CLIENT_SECRET, GOOGLE_ADS_DEVELOPER_TOKEN "
            "ve GOOGLE_ADS_REFRESH_TOKEN alanlarının dolu olduğundan emin olun."
        )

    credentials = {
        "developer_token": developer_token,
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_token,
        "use_proto_plus": True
    }

    effective_login_id = login_customer_id.replace("-", "").strip() if login_customer_id else default_login_id
    if effective_login_id:
        credentials["login_customer_id"] = effective_login_id

    return GoogleAdsClient.load_from_dict(credentials)


def clean_customer_id(customer_id: str) -> str:
    """Müşteri ID'sindeki tire (-) işaretlerini ve boşlukları temizler."""
    return str(customer_id).replace("-", "").strip()


@mcp.tool()
def list_accounts() -> str:
    """
    MCC (Yönetici) hesabına bağlı tüm müşteri alt hesaplarını listeler.
    Hesap adı, müşteri ID'si, para birimi ve durumunu döner.
    """
    try:
        client = get_google_ads_client()
        mcc_id = clean_customer_id(os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID", ""))
        if not mcc_id:
            return "Hata: GOOGLE_ADS_LOGIN_CUSTOMER_ID tanımlanmamış."

        ga_service = client.get_service("GoogleAdsService")
        query = """
            SELECT
                customer_client.client_customer,
                customer_client.level,
                customer_client.manager,
                customer_client.descriptive_name,
                customer_client.currency_code,
                customer_client.time_zone,
                customer_client.id,
                customer_client.status
            FROM customer_client
            WHERE customer_client.level <= 1
        """
        response = ga_service.search(customer_id=mcc_id, query=query)
        accounts = []
        for row in response:
            cc = row.customer_client
            # Güncel müşteri adını doğrudan customer kaynağından da çekebiliriz
            cid_str = str(cc.id)
            name = cc.descriptive_name or "İsimsiz Hesap"
            accounts.append({
                "id": cid_str,
                "name": name,
                "is_manager": cc.manager,
                "status": cc.status.name if hasattr(cc.status, "name") else str(cc.status),
                "currency": cc.currency_code,
                "time_zone": cc.time_zone
            })
        return json.dumps({"success": True, "accounts": accounts}, ensure_ascii=False, indent=2)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def update_account_name(customer_id: str, new_name: str) -> str:
    """
    Belirli bir reklam hesabının görünen adını (Descriptive Name) günceller.
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si (örn: '209-844-6709')
        new_name: Hesabın yeni adı (örn: 'Tuzla Yol Yardım')
    """
    cid = clean_customer_id(customer_id)
    try:
        client = get_google_ads_client()
        customer_service = client.get_service("CustomerService")
        customer_op = client.get_type("CustomerOperation")
        customer = customer_op.update
        customer.resource_name = customer_service.customer_path(cid)
        customer.descriptive_name = new_name.strip()
        
        client.copy_from(
            customer_op.update_mask,
            field_mask_pb2.FieldMask(paths=["descriptive_name"])
        )
        
        response = customer_service.mutate_customer(customer_id=cid, operation=customer_op)
        return json.dumps({
            "success": True,
            "message": f"Hesap {cid} adı başarıyla '{new_name}' olarak güncellendi.",
            "resource_name": response.result.resource_name
        }, ensure_ascii=False)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def get_campaign_performance(customer_id: str, days: int = 30) -> str:
    """
    Belirli bir müşteri hesabındaki kampanyaların performans metriklerini çeker.
    Harcama, Tıklama, Gösterim, Dönüşüm, ROAS ve Dönüşüm Başı Maliyet değerlerini getirir.
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si (örn: '1234567890' veya '123-456-7890')
        days: Kaç günlük veri çekileceği (varsayılan: 30)
    """
    cid = clean_customer_id(customer_id)
    try:
        client = get_google_ads_client()
        ga_service = client.get_service("GoogleAdsService")
        
        date_filter = f"DURING LAST_{days}_DAYS" if days in [7, 14, 30] else "DURING LAST_30_DAYS"
        
        query = f"""
            SELECT
                campaign.id,
                campaign.name,
                campaign.status,
                campaign_budget.amount_micros,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions,
                metrics.conversions_value,
                metrics.cost_per_conversion,
                metrics.average_cpc
            FROM campaign
            WHERE segments.date {date_filter}
            ORDER BY metrics.cost_micros DESC
        """
        response = ga_service.search(customer_id=cid, query=query)
        campaigns = []
        for row in response:
            cost = row.metrics.cost_micros / 1_000_000 if row.metrics.cost_micros else 0.0
            conv = row.metrics.conversions or 0.0
            conv_val = row.metrics.conversions_value or 0.0
            roas = (conv_val / cost) if cost > 0 else 0.0
            cpa = (cost / conv) if conv > 0 else 0.0
            daily_budget = (row.campaign_budget.amount_micros / 1_000_000) if row.campaign_budget.amount_micros else 0.0

            campaigns.append({
                "campaign_id": str(row.campaign.id),
                "name": row.campaign.name,
                "status": row.campaign.status.name if hasattr(row.campaign.status, "name") else str(row.campaign.status),
                "daily_budget": round(daily_budget, 2),
                "impressions": row.metrics.impressions,
                "clicks": row.metrics.clicks,
                "cost": round(cost, 2),
                "conversions": round(conv, 2),
                "conversions_value": round(conv_val, 2),
                "roas": round(roas, 2),
                "cpa": round(cpa, 2)
            })
        return json.dumps({"success": True, "customer_id": cid, "campaigns": campaigns}, ensure_ascii=False, indent=2)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def get_search_terms(customer_id: str, days: int = 14, limit: int = 50) -> str:
    """
    Reklamları tetikleyen gerçek kullanıcı arama terimlerini (Search Terms) inceler.
    Gereksiz harcama yapan kelimeleri tespit etmek ve negatif kelime eklemek için kullanılır.
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si
        days: İncelenecek gün sayısı (7, 14, 30)
        limit: Çekilecek maksimum arama terimi sayısı (varsayılan: 50)
    """
    cid = clean_customer_id(customer_id)
    try:
        client = get_google_ads_client()
        ga_service = client.get_service("GoogleAdsService")
        date_filter = f"DURING LAST_{days}_DAYS" if days in [7, 14, 30] else "DURING LAST_14_DAYS"
        
        query = f"""
            SELECT
                campaign.name,
                ad_group.name,
                search_term_view.search_term,
                search_term_view.status,
                metrics.impressions,
                metrics.clicks,
                metrics.cost_micros,
                metrics.conversions
            FROM search_term_view
            WHERE segments.date {date_filter}
            ORDER BY metrics.cost_micros DESC
            LIMIT {limit}
        """
        response = ga_service.search(customer_id=cid, query=query)
        terms = []
        for row in response:
            cost = row.metrics.cost_micros / 1_000_000 if row.metrics.cost_micros else 0.0
            terms.append({
                "campaign": row.campaign.name,
                "ad_group": row.ad_group.name,
                "search_term": row.search_term_view.search_term,
                "impressions": row.metrics.impressions,
                "clicks": row.metrics.clicks,
                "cost": round(cost, 2),
                "conversions": row.metrics.conversions
            })
        return json.dumps({"success": True, "search_terms": terms}, ensure_ascii=False, indent=2)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def update_campaign_status(customer_id: str, campaign_id: str, status: str) -> str:
    """
    Bir kampanyanın durumunu değiştirir (ENABLED veya PAUSED).
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si
        campaign_id: Değiştirilecek kampanyanın ID'si
        status: 'ENABLED' (Yayında) veya 'PAUSED' (Duraklatıldı)
    """
    cid = clean_customer_id(customer_id)
    camp_id = str(campaign_id).strip()
    status_upper = status.strip().upper()
    
    if status_upper not in ["ENABLED", "PAUSED"]:
        return "Hata: status sadece 'ENABLED' veya 'PAUSED' olabilir."

    try:
        client = get_google_ads_client()
        campaign_service = client.get_service("CampaignService")
        campaign_operation = client.get_type("CampaignOperation")
        
        campaign = campaign_operation.update
        campaign.resource_name = campaign_service.campaign_path(cid, camp_id)
        
        status_enum = client.enums.CampaignStatusEnum
        campaign.status = status_enum.ENABLED if status_upper == "ENABLED" else status_enum.PAUSED
        client.copy_from(
            campaign_operation.update_mask,
            field_mask_pb2.FieldMask(paths=["status"])
        )
        
        response = campaign_service.mutate_campaigns(customer_id=cid, operations=[campaign_operation])
        return json.dumps({
            "success": True,
            "message": f"Kampanya {camp_id} durumu başarıyla '{status_upper}' olarak güncellendi.",
            "resource_name": response.results[0].resource_name
        }, ensure_ascii=False)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def update_campaign_budget(customer_id: str, campaign_id: str, new_daily_budget: float) -> str:
    """
    Bir kampanyanın günlük bütçesini günceller.
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si
        campaign_id: Bütçesi değiştirilecek kampanyanın ID'si
        new_daily_budget: Yeni günlük bütçe tutarı (TL/USD vb. para biriminde)
    """
    cid = clean_customer_id(customer_id)
    camp_id = str(campaign_id).strip()
    try:
        client = get_google_ads_client()
        ga_service = client.get_service("GoogleAdsService")
        
        query = f"SELECT campaign.id, campaign_budget.resource_name FROM campaign WHERE campaign.id = {camp_id}"
        response = ga_service.search(customer_id=cid, query=query)
        budget_resource_name = None
        for row in response:
            budget_resource_name = row.campaign_budget.resource_name
            break
            
        if not budget_resource_name:
            return json.dumps({"success": False, "error": f"Kampanya {camp_id} veya bütçesi bulunamadı."}, ensure_ascii=False)

        budget_service = client.get_service("CampaignBudgetService")
        budget_operation = client.get_type("CampaignBudgetOperation")
        budget = budget_operation.update
        budget.resource_name = budget_resource_name
        budget.amount_micros = int(new_daily_budget * 1_000_000)
        
        client.copy_from(
            budget_operation.update_mask,
            field_mask_pb2.FieldMask(paths=["amount_micros"])
        )
        
        budget_response = budget_service.mutate_campaign_budgets(customer_id=cid, operations=[budget_operation])
        return json.dumps({
            "success": True,
            "message": f"Kampanya {camp_id} günlük bütçesi {new_daily_budget} olarak güncellendi.",
            "budget_resource": budget_response.results[0].resource_name
        }, ensure_ascii=False)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def create_conversion_action(customer_id: str, name: str, category: str = "PURCHASE") -> str:
    """
    Müşteri hesabında yeni bir Dönüşüm İşlemi (Conversion Action / Goal) oluşturur.
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si
        name: Dönüşümün adı (örn: 'Siparis_Tamamlandi', 'Lead_Formu')
        category: Dönüşüm kategorisi (PURCHASE, SUBMIT_LEAD_FORM, CONTACT, SIGNUP, ADD_TO_CART vb.)
    """
    cid = clean_customer_id(customer_id)
    try:
        client = get_google_ads_client()
        conversion_service = client.get_service("ConversionActionService")
        conversion_operation = client.get_type("ConversionActionOperation")
        
        conversion_action = conversion_operation.create
        conversion_action.name = name
        conversion_action.type_ = client.enums.ConversionActionTypeEnum.ConversionActionType.WEBPAGE
        
        category_enum = getattr(client.enums.ConversionActionCategoryEnum.ConversionActionCategory, category.upper(), None)
        if category_enum:
            conversion_action.category = category_enum
        
        conversion_action.status = client.enums.ConversionActionStatusEnum.ConversionActionStatus.ENABLED
        
        response = conversion_service.mutate_conversion_actions(customer_id=cid, operations=[conversion_operation])
        return json.dumps({
            "success": True,
            "message": f"Dönüşüm hedefi '{name}' başarıyla oluşturuldu.",
            "resource_name": response.results[0].resource_name
        }, ensure_ascii=False)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


@mcp.tool()
def execute_gaql_query(customer_id: str, query: str) -> str:
    """
    Özel ve gelişmiş analizler için Google Ads Query Language (GAQL) sorgusu çalıştırır (Sadece Okuma / SELECT).
    
    Args:
        customer_id: 10 haneli Google Ads müşteri ID'si
        query: Geçerli bir GAQL SELECT sorgusu (örn: 'SELECT campaign.name, metrics.cost_micros FROM campaign')
    """
    cid = clean_customer_id(customer_id)
    if not query.strip().upper().startswith("SELECT"):
        return "Güvenlik Uyarısı: Sadece SELECT ile başlayan okuma sorguları çalıştırılabilir."
        
    try:
        client = get_google_ads_client()
        ga_service = client.get_service("GoogleAdsService")
        response = ga_service.search(customer_id=cid, query=query)
        
        results = []
        for i, row in enumerate(response):
            if i >= 100:
                break
            results.append(str(row).strip())
            
        return json.dumps({"success": True, "count": len(results), "sample": results[:10]}, ensure_ascii=False)
    except GoogleAdsException as ex:
        return json.dumps({"success": False, "error": str(ex)}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)}, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run(transport="stdio")
