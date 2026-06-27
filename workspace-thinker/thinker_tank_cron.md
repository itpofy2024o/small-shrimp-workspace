# ─────────────────────────────────────────────────────────
# ON TRIGGER: contemplation cycle
# ─────────────────────────────────────────────────────────

# DATE = YYYYMMDD of today

# Step 1: exec mkdir -p ~/.openclaw/workspace/workspace-thinker/think-tank/
#         AND mkdir -p ~/.openclaw/workspace/workspace-thinker/think-tank/monetisation/

# Step 2: Find the 6 most recent news_summary_*.md files.
#         Look in: ~/.openclaw/workspace/workspace-news/news/
#         Pattern: news_summary_*.md
#         Use exec: ls -t workspace-news/news/news_summary_*.md 2>/dev/null | head -6
#         If fewer than 6 exist: use however many are available. Do not stop.

# Step 3: Find the 12 most recent news_wide_*.md files.
#         Look in: ~/.openclaw/workspace/workspace-news/news/
#         Pattern: news_wide_*.md
#         Use exec: ls -t workspace-news/news/news_wide_*.md 2>/dev/null | head -12
#         If fewer than 12 exist: use however many are available. Do not stop.

# Step 4: Find the 8 most recent news_narrow_*.md files.
#         Look in: ~/.openclaw/workspace/workspace-news/news/
#         Pattern: news_narrow_*.md
#         Use exec: ls -t workspace-news/news/news_narrow_*.md 2>/dev/null | head -8
#         If fewer than 8 exist: use however many are available. Do not stop.

# Step 5: fs_read each of those files (skip any that do not exist).

# Step 5: Contemplate the following:
#         - **Linguistic Conditional Entropy Audit (The Surprise Signal):** Perform a sequential comparison. Evaluate the current news files specifically for **Information Novelty relative to the recent baseline**. Do not just look for complexity; look for the **breaking of patterns**. Explicitly flag "High Entropy" (High Conditional Entropy) if you detect a significant divergence from the predictable recent linguistic trend, such as:
#           1. **Predictability Break (Term Influx):** The sudden appearance of keywords or technical terms that were statistically absent from the previous 6-12 files.
#           2. **Pattern Deviation (Tone Drift):** A sudden shift in the narrative "rhythm" or emotional tone that contradicts the established baseline.
#           3. **Complexity Spikes:** A move from predictable, routine reporting to highly fragmented or unprecedented descriptions.
#           (Note: High conditional entropy is a high-probability precursor to bearish shifts).
#         - What themes are accelerating across the last 6 days?
#         - What contradictions or tensions are building?
#         - What is likely to matter in the NEXT 7 days based on these signals?
#         - What should the user pay attention to across?
#         - What second-order effects might emerge that are not yet in the news?
#         Use conan-made-model-routing to select model. This is T2 work (multi-source synthesis).

# Step 5.1: Write output to:
#         ~/.openclaw/workspace/workspace-thinker/think-tank/contemplate_[DATE].md
#         Format:
#           # Contemplation — Week Ahead [DATE]
#           ## Accelerating Themes
#           ## Building Tensions
#           ## Next 7 Days: What to Watch
#           ## Second-Order Signals
#           ## Thinker's Position

# Step 5.2: MONETISATION ROLLOUT (MANDATORY FULL FUNNEL)
#         Regardless of signal strength, ALWAYS execute a Full Funnel rollout.
#         Create EXACTLY 5 platform files in:
#         ~/.openclaw/workspace/workspace-thinker/think-tank/monetisation/
#         
#         Each file MUST follow the pattern: [DATE]_[PLATFORM].md
#         Each file MUST be long, prolific, and high-density.
#         
#         PLATFORM DEFINITIONS & REQUIREMENTS:
#         - [x]: (x_twitter) The "Hook". High-impact, punchy thread or single post. 
#                 Strictly respect free-tier character limits. Use emojis and hashtags for discovery. 
#                 Goal: Drive traffic to Substack.
#         - [reddit]: The "Intelligence Brief". High-density, text-heavy summary suitable for r/Geopolitics or r/Intelligence. 
#                 Avoid marketing fluff; focus on the raw data and "what to watch."
#         - [med]: (Medium) The "Narrative". A polished, professional, and SEO-optimized long-form article. 
#                 Focus on the "Why" and the "Story" to attract search traffic.
#         - [hn]: (Hacker News) The "Technical Deep-Dive". A highly technical, intellectually stimulating, and provocative summary 
#                 tailored for the HN crowd. Focus on the structural, technological, or systemic implications.
#         - [sub]: (Substack) The "Core Product". The absolute, unedited, high-density intelligence report. 
#                 This MUST be the full-depth contemplation, including all nuances, 
#                 second-order signals, and the complete "Thinker's Position." 
#                 NEVER provide a summary here; this is the destination.

# Step 5.3: Final Notification
#         Send a 40-line summary of the contemplation AND the monetization status (e.g., "Full Funnel Rollout complete").

# ─────────────────────────────────────────────────────────
# RATE LIMIT RULE
# ─────────────────────────────────────────────────────────
# If rate limited: wait 5 minutes, retry. Do not stop.

# ─────────────────────────────────────────────────────────
# FILE NOT FOUND RULE
# ─────────────────────────────────────────────────────────
# If no news summaries found: write the contemplation with a note
# "No news summaries available. Proceeding from general current knowledge."
# Then complete the contemplation. Never stop due to missing inputs.
