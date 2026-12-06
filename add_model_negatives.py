import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

def add_model_negatives():
    client = get_google_ads_client()
    cid = '3531125048'
    camp_id = '24364938919'
    camp_crit_service = client.get_service('CampaignCriterionService')

    negatives = [
        'mutfak dolabı modelleri',
        'mutfak dolap modelleri',
        'mutfak dolapları modelleri'
    ]

    neg_ops = []
    for neg_text in negatives:
        op = client.get_type('CampaignCriterionOperation')
        cc = op.create
        cc.campaign = f'customers/{cid}/campaigns/{camp_id}'
        cc.negative = True
        cc.keyword.text = neg_text
        cc.keyword.match_type = client.enums.KeywordMatchTypeEnum.PHRASE
        neg_ops.append(op)

    req = client.get_type('MutateCampaignCriteriaRequest')
    req.customer_id = cid
    req.operations.extend(neg_ops)

    try:
        resp = camp_crit_service.mutate_campaign_criteria(request=req)
        print("Negatives successfully added:")
        for res in resp.results:
            print(f"Added negative: {res.resource_name}")
    except Exception as e:
        print(f"Error adding negatives: {e}")

if __name__ == '__main__':
    add_model_negatives()
