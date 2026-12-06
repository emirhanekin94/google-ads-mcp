import sys
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')

def inspect_account(name, cid):
    print("\n" + "="*70)
    print(f"{name} ({cid})")
    print("="*70)

    # 1. Campaign details + bidding + daily breakdown (last 14 days)
    q_camp = """
    SELECT campaign.id, campaign.name, campaign.status, campaign.serving_status,
           campaign.bidding_strategy_type,
           campaign.target_spend.cpc_bid_ceiling_micros,
           campaign.manual_cpc.enhanced_cpc_enabled,
           campaign_budget.amount_micros,
           segments.date,
           metrics.impressions, metrics.clicks, metrics.cost_micros,
           metrics.average_cpc, metrics.conversions, metrics.all_conversions,
           metrics.search_impression_share,
           metrics.search_rank_lost_impression_share,
           metrics.search_budget_lost_impression_share,
           metrics.search_top_impression_share,
           metrics.search_absolute_top_impression_share
    FROM campaign
    WHERE segments.date DURING LAST_14_DAYS
    ORDER BY segments.date DESC
    """
    print("\n--- KAMPANYA GUNLUK KIRILIM (SON 14 GUN) ---")
    for r in ga.search(customer_id=cid, query=q_camp):
        c = r.campaign
        m = r.metrics
        b = r.campaign_budget
        print(f"{r.segments.date} | Camp {c.id} '{c.name}' [{c.status.name}/{c.serving_status.name}] "
              f"Strat={c.bidding_strategy_type.name} Bud={b.amount_micros/1e6:.0f}TL | "
              f"Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.2f}TL "
              f"AvgCPC={m.average_cpc/1e6:.2f}TL Conv={m.conversions} AllConv={m.all_conversions} | "
              f"IS={m.search_impression_share:.0%} TopIS={m.search_top_impression_share:.0%} "
              f"AbsTopIS={m.search_absolute_top_impression_share:.0%} "
              f"RankLost={m.search_rank_lost_impression_share:.0%} BudLost={m.search_budget_lost_impression_share:.0%}")

    # 2. Ad Groups + Keyword position_estimates (first page / top of page / first position CPC!)
    q_kw = """
    SELECT ad_group.id, ad_group.name, ad_group.status, ad_group.cpc_bid_micros,
           ad_group_criterion.criterion_id, ad_group_criterion.keyword.text,
           ad_group_criterion.keyword.match_type, ad_group_criterion.status,
           ad_group_criterion.cpc_bid_micros,
           ad_group_criterion.effective_cpc_bid_micros,
           ad_group_criterion.position_estimates.first_page_cpc_micros,
           ad_group_criterion.position_estimates.top_of_page_cpc_micros,
           ad_group_criterion.position_estimates.first_position_cpc_micros,
           ad_group_criterion.quality_info.quality_score,
           ad_group_criterion.quality_info.creative_quality_score,
           ad_group_criterion.quality_info.post_click_quality_score,
           ad_group_criterion.quality_info.search_predicted_ctr,
           metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions
    FROM keyword_view
    WHERE segments.date DURING LAST_30_DAYS
      AND ad_group.status = 'ENABLED'
      AND ad_group_criterion.status = 'ENABLED'
    ORDER BY metrics.impressions DESC, ad_group_criterion.position_estimates.top_of_page_cpc_micros DESC
    LIMIT 40
    """
    print("\n--- KEYWORD TEKLIF / TAHMINI SAYFA/UST TBM VE KALITE PUANLARI ---")
    for r in ga.search(customer_id=cid, query=q_kw):
        ag = r.ad_group
        kw = r.ad_group_criterion
        pe = kw.position_estimates
        qi = kw.quality_info
        m = r.metrics
        print(f"[{ag.name}] [{kw.keyword.match_type.name}] '{kw.keyword.text}' | "
              f"AG_Bid={ag.cpc_bid_micros/1e6:.0f} KW_EffBid={kw.effective_cpc_bid_micros/1e6:.0f} | "
              f"1stPage={pe.first_page_cpc_micros/1e6:.1f} TopPage={pe.top_of_page_cpc_micros/1e6:.1f} 1stPos={pe.first_position_cpc_micros/1e6:.1f} | "
              f"QS={qi.quality_score} (CTR={qi.search_predicted_ctr.name} Ad={qi.creative_quality_score.name} LP={qi.post_click_quality_score.name}) | "
              f"Impr={m.impressions} Click={m.clicks} Cost={m.cost_micros/1e6:.1f} Conv={m.conversions}")

    # 3. Conversion actions + tag snippets + attribution
    q_conv = """
    SELECT conversion_action.id, conversion_action.name, conversion_action.status,
           conversion_action.category, conversion_action.origin,
           conversion_action.primary_for_goal, conversion_action.counting_type,
           conversion_action.tag_snippets,
           metrics.all_conversions, metrics.conversions
    FROM conversion_action
    """
    print("\n--- DONUSUM AKSIYONLARI VE TAG SNIPPETLERI ---")
    try:
        for r in ga.search(customer_id=cid, query=q_conv):
            ca = r.conversion_action
            m = r.metrics
            print(f"ID={ca.id} | '{ca.name}' | Status={ca.status.name} | Cat={ca.category.name} | Origin={ca.origin.name} | Primary={ca.primary_for_goal} | AllConv={m.all_conversions}")
            for ts in ca.tag_snippets:
                print(f"  Snippet [{ts.type_.name}]:")
                if ts.event_snippet:
                    print("   event:", ts.event_snippet.strip().replace("\n", " "))
    except Exception as e:
        print("Conv with metrics error:", e)
        q_conv2 = """
        SELECT conversion_action.id, conversion_action.name, conversion_action.status,
               conversion_action.category, conversion_action.origin,
               conversion_action.primary_for_goal, conversion_action.counting_type,
               conversion_action.tag_snippets
        FROM conversion_action
        """
        for r in ga.search(customer_id=cid, query=q_conv2):
            ca = r.conversion_action
            print(f"ID={ca.id} | '{ca.name}' | Status={ca.status.name} | Cat={ca.category.name} | Origin={ca.origin.name} | Primary={ca.primary_for_goal}")
            for ts in ca.tag_snippets:
                print(f"  Snippet [{ts.type_.name}]:")
                if ts.event_snippet:
                    print("   event:", ts.event_snippet.strip().replace("\n", " "))

    # 4. Change history (last 7 days) - what did Sonnet actually change?
    q_chg = """
    SELECT change_event.change_date_time, change_event.change_resource_type,
           change_event.resource_change_operation, change_event.changed_fields,
           change_event.user_email
    FROM change_event
    WHERE change_event.change_date_time DURING LAST_7_DAYS
    ORDER BY change_event.change_date_time DESC
    LIMIT 20
    """
    print("\n--- SON 7 GUN DEGISIKLIK GECMISI (ilk 20) ---")
    try:
        for r in ga.search(customer_id=cid, query=q_chg):
            ce = r.change_event
            print(f"{ce.change_date_time} | {ce.resource_change_operation.name} {ce.change_resource_type.name} | fields={list(ce.changed_fields.paths)}")
    except Exception as e:
        print("Change event err:", e)

inspect_account("GEBZE CEKICI", "8754671480")
inspect_account("MARMARA CEKICI", "5413577815")
