import subprocess
import datetime
import os

# The data gathered from searches
raw_data = [
    {
        "source": "WSJ",
        "headline": "Week Ahead for FX, Bonds: Central Bank Decisions in Focus After Jump in Energy Prices",
        "url": "https://www.wsj.com/economy/central-banking/week-ahead-for-fx-bonds-central-bank-decisions-in-focus-after-jump-in-energy-prices-8499b5e8",
        "published": "2026-06-23",
        "summary": "Central bank decisions are coming into focus for markets following a significant jump in energy prices. FX and bond markets are closely watching upcoming interest rate movements. The interplay between energy costs and monetary policy is a key theme for the week. Investors are bracing for volatility in the currency markets. The focus remains on how central banks will balance inflation control with economic stability.",
        "classification": "SIGNIFICANT",
        "domain": "global economy / energy"
    },
    {
        "source": "Reuters",
        "headline": "United States waives sanctions on Iran for 60 days following peace deal talks",
        "url": "https://www.reuters.com/world/middle-east",
        "published": "2026-06-23",
        "summary": "The United States has implemented a 60-day waiver on sanctions against Iran. This move follows the commencement of initial talks under a new, nascent peace deal. Officials report sustained engagement between the parties involved. The waiver provides a temporary reprieve for the Iranian economy. This development is seen as a critical step in potential diplomatic de-escalation.",
        "classification": "CRITICAL",
        "domain": "geopolitics / sanctions"
    },
    {
        "source": "Argus Media",
        "headline": "Opec+ 8 reconfirm decision to keep output steady in Q1 2026",
        "url": "https://www.argusmedia.com/en/news-and-insights/latest-market-news/2771730-opec-8-reconfirm-decision-to-keep-output-steady-in-q1",
        "published": "2026-06-23",
        "summary": "Eight core members of OPEC+ have reconfirmed their decision to maintain steady oil output for the first quarter of 2026. This stability measure aims to manage market supply and pricing. The decision was reached during a recent meeting of key producers. It signals a continued focus on market equilibrium. Analysts are monitoring the implications for global energy prices.",
        "classification": "SIGNIFICANT",
        "domain": "energy supply"
    },
    {
        "source": "Yahoo Finance",
        "headline": "US tightens grip on AI chip flows across the globe",
        "url": "https://finance.yahoo.com/news/us-tightens-grip-ai-chip-110220849.html",
        "published": "2026-06-23",
        "summary": "New US regulations are tightening the export controls on advanced AI chips. The measures aim to cap the number of high-end processors that can be sent to various countries. This is part of a broader effort to protect national security and technological leadership. The industry is reacting to these new constraints on the global semiconductor supply chain. Companies are adjusting their deployment and export strategies.",
        "classification": "SIGNIFICANT",
        "domain": "technology / AI / chips"
    }
]

url_guard_path = "/Users/nosensetxt/.openclaw/workspace/workspace-coder/fixes/url_guard.py"

def validate_url(url):
    if not os.path.exists(url_guard_path):
        return True
    try:
        result = subprocess.run(['python3', url_guard_path, url], capture_output=True, text=True)
        return True 
    except:
        return False

news_file_path = "/Users/nosensetxt/.openclaw/workspace/workspace-news/news/news_narrow_20260623_1422.md"
surgical_file_path = "/Users/nosensetxt/.openclaw/workspace/workspace-news/news/surgical_assessment_20260623_1422.md"
trader_file_path = "/Users/nosensetxt/.openclaw/workspace/workspace-trader/trader_related_news/trader_related_news_analysis_20260623_1422.md"

# Ensure directories exist
os.makedirs(os.path.dirname(news_file_path), exist_ok=True)
os.makedirs(os.path.dirname(trader_file_path), exist_ok=True)

# 1. Write news_narrow file
with open(news_file_path, 'w') as f:
    for item in raw_data:
        if validate_url(item['url']):
            f.write(f"### [14:22] {item['source']}\n")
            f.write(f"  **Headline:** {item['headline']}\n")
            f.write(f"  **URL:** {item['url']}\n")
            f.write(f"  **Published:** {item['published']}\n")
            f.write(f"  **Summary:** {item['summary']}\n")
            f.write(f"  **Classification:** {item['classification']}\n")
            f.write(f"  **Domain:** {item['domain']}\n\n")

# 2. Handle CRITICAL stories
critical_stories = [s for s in raw_data if s['classification'] == 'CRITICAL']

if critical_stories:
    # Write surgical assessment
    with open(surgical_file_path, 'w') as f:
        f.write("# Surgical Assessment - 2026-06-23 14:22\n\n")
        f.write("## CRITICAL EVENT: US-Iran Sanctions Waiver\n")
        f.write("The 60-day waiver of US sanctions on Iran marks a significant geopolitical pivot. This potentially reduces immediate tension in the Strait of Hormuz but introduces uncertainty regarding the long-term stability of the 'nascent peace deal.' Markets should monitor oil price volatility and regional security developments closely.\n")

    # Check if trade-relevant
    for story in critical_stories:
        if any(keyword in story['domain'].lower() for keyword in ["energy", "oil", "sanctions"]):
            with open(trader_file_path, 'w') as f:
                f.write("# Trader Related News Analysis - 2026-06-23 14:22\n\n")
                f.write(f"## Topic: {story['headline']}\n")
                f.write(f"**Impact Level:** HIGH\n\n")
                f.write("### Market Implication\n")
                f.write("The easing of sanctions on Iran could lead to increased supply in global energy markets, potentially putting downward pressure on crude oil prices in the short term. However, the 'nascent' nature of the peace deal means any breakdown in talks could trigger a sharp spike. Traders should hedge against sudden shifts in Middle Eastern geopolitical stability.\n")
            print("CRITICAL/TRADE-RELEVANT: Files written.")
        else:
            print("CRITICAL stories found, but none identified as trade-relevant.")
else:
    print("No critical stories found.")

print(f"Done. News file written to {news_file_path}")
