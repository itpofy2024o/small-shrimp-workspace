
import subprocess

urls = [
    "https://www.reuters.com/commentary/reuters-open-interest/global-markets-view-usa-2026-06-16/",
    "https://finance.yahoo.com/markets/stocks/articles/spacex-stock-hit-2-trillion-084400141.html",
    "https://finance.yahoo.com/markets/stocks/articles/nvda-reclaims-5-trillion-market-033052329.html",
    "https://www.cnn.com/2026/06/16/tv/video/amanpour-hungary-orban-magyar-ukraine-europe",
    "https://oilprice.com/Energy/Energy-General/US-Average-Gasoline-Prices-Slide-Below-4-Per-Gallon.html",
    "https://www.wsj.com/tech/qualcomm-is-a-rare-ai-chip-value-play-3e09f70b",
    "https://www.axios.com/2026/06/16/ai-nvidia-bonds-debt",
    "https://www.insidermonkey.com/blog/what-makes-taiwan-semiconductor-manufacturing-tsm-a-strong-bet-1782692/",
    "https://www.politico.com/newsletters/politico-pulse/2026/06/16/iowa-house-challenger-says-kennedy-intervened-00962916",
    "https://www.haaretz.com/israel-news/elections/2026-06-16/ty-article-magazine/.premium/arab-parties-are-talking-unity-their-voters-have-much-bigger-issues/0000019e-cf4a-d142-a19e-ffcbfa0c0000"
]

guard_path = "/Users/nosensetxt/.openclaw/workspace/workspace-coder/fixes/url_guard.py"

print("Starting URL validation...")
for url in urls:
    try:
        # Using subprocess.run with input to pass URL to stdin as the script expects
        result = subprocess.run(["python3", guard_path], input=url, capture_output=True, text=True, check=True)
        # If it exits with 0, it's valid
        print(f"URL: {url} | Status: VALID")
    except subprocess.CalledProcessError as e:
        # If it exits with non-zero, it's invalid
        print(f"URL: {url} | Status: INVALID")
    except Exception as e:
        print(f"URL: {url} | Exception: {str(e)}")

print("Validation complete.")
