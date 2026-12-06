from server import get_google_ads_client

def add_negatives():
    client = get_google_ads_client()
    campaign_criterion_service = client.get_service("CampaignCriterionService")
    cid = "3531125048"
    camp_id = "24364938919"

    negative_keywords = [
        # Hazır & Ucuz Arayanlar
        "hazır",
        "hazır dolap",
        "hazır mutfak",
        "ucuz",
        "en ucuz",
        "uygun fiyatlı hazır",
        
        # Mağazalar & Pazaryerleri
        "ikea",
        "ıkea",
        "koçtaş",
        "bauhaus",
        "tekzen",
        "vivense",
        "trendyol",
        "hepsiburada",
        "amazon",
        "a101",
        "bim",
        "şok",
        
        # 2. El & Çıkma
        "ikinci el",
        "2 el",
        "2.el",
        "sahibinden",
        "letgo",
        "spot",
        "çıkma",
        "cikma",
        
        # Boyama, Folyo & Hobi
        "boyama",
        "boya",
        "folyo",
        "folyo kaplama",
        "yapışkanlı folyo",
        "kendin yap",
        
        # Donanım, Kulp, Menteşe (Sadece parça arayanlar)
        "kulp",
        "kulpları",
        "menteşe",
        "menteşesi",
        "rayı",
        "tamir",
        "tamiri",
        "yedek parça",
        
        # İş İlanı, Bedava & Çizim
        "bedava",
        "ücretsiz",
        "iş ilanı",
        "iş ilanları",
        "eleman",
        "maaş",
        "staj",
        "çizim programı",
        "autocad",
        
        # Alakasız Dolap Türleri
        "bez dolap",
        "demir dolap",
        "çelik dolap",
        "soyunma dolabı"
    ]

    operations = []
    for kw in negative_keywords:
        op = client.get_type("CampaignCriterionOperation")
        crit = op.create
        crit.campaign = f"customers/{cid}/campaigns/{camp_id}"
        crit.negative = True
        crit.keyword.text = kw
        crit.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
        operations.append(op)

    print(f"Toplam {len(operations)} negatif kelime ekleniyor...")
    # Batch mutate
    res = campaign_criterion_service.mutate_campaign_criteria(customer_id=cid, operations=operations)
    print(f"Başarıyla eklendi! Toplam eklenen: {len(res.results)}")
    for r in res.results[:5]:
        print("Örnek:", r.resource_name)

if __name__ == "__main__":
    add_negatives()

