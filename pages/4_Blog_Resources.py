"""
Page 5: Blog and Digital Resources (pages/4_Blog_Resources.py)
Demonstrates digital curation across six required themes with verified Canadian & global links.
"""

import streamlit as st

from data.resources import CATEGORIES, RESOURCES
from data.ui import VIDEOS_DIR, init_page, render_footer, render_section_header

init_page(
    page_title="Blog & Digital Resources | Digital Society Canada",
    page_icon="📚",
)

# ---------------------------------------------------------------------------
# PAGE HEADER
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="page-header-box">
        <h1>Explore Digital Media and Learning Resources</h1>
        <p>
            A curated collection of verified Canadian government reports, statistical portals,
            peer-reviewed research, and educational videos supporting digital literacy and
            responsible innovation.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# FEATURED EDITORIAL BRIEFING & EDUCATIONAL VIDEOS
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Multimedia & Digital Curation",
    title="Featured Educational Videos & Briefings",
    lead="Watch our platform briefing alongside MediaSmarts' verified Canadian digital literacy video.",
)

vid_col1, vid_col2 = st.columns(2, gap="large")
with vid_col1:
    st.markdown(
        """
        <div class="editorial-card blue-top" style="margin-bottom:0.75rem;">
            <span class="card-tag">Platform Explainer Video</span>
            <h3 class="card-title">Digital Society Canada: Key Research Themes</h3>
            <p class="card-body">
                A concise visual overview connecting Canadian broadband equity, youth online
                safety, cultural transformation, and the conceptual FPINK digital fashion model.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    local_vid = VIDEOS_DIR / "digital_society_overview.mp4"
    if local_vid.exists():
        st.video(str(local_vid))

with vid_col2:
    st.markdown(
        """
        <div class="editorial-card pink-top" style="margin-bottom:0.75rem;">
            <span class="card-tag pink">MediaSmarts Educational Video</span>
            <h3 class="card-title">Break the Fake: How to Tell What's True Online</h3>
            <p class="card-body">
                Produced by MediaSmarts (Canada's Centre for Digital Media Literacy), this video
                teaches practical fact-checking habits to evaluate online claims and misinformation.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.video("https://www.youtube.com/watch?v=dFLQA3iN2lQ")

# ---------------------------------------------------------------------------
# INTERACTIVE RESOURCE DIRECTORY FILTERS
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Curated Directory",
    title="Browse Credible Reports, Portals & Academic Sources",
    lead="Filter by topic category, resource type, or keyword to explore verified external publications.",
)

filter_col1, filter_col2, filter_col3 = st.columns([1.4, 1, 1.2], gap="medium")
with filter_col1:
    selected_category = st.selectbox(
        "Filter by Category",
        options=["All Categories"] + CATEGORIES,
        index=0,
    )
with filter_col2:
    all_types = sorted({r["type"] for r in RESOURCES})
    selected_type = st.selectbox(
        "Filter by Resource Type",
        options=["All Types"] + all_types,
        index=0,
    )
with filter_col3:
    search_query = st.text_input(
        "Search by Keyword or Organisation",
        placeholder="e.g., Statistics Canada, privacy, broadband...",
    ).strip().lower()

filtered = []
for item in RESOURCES:
    if selected_category != "All Categories" and item["category"] != selected_category:
        continue
    if selected_type != "All Types" and item["type"] != selected_type:
        continue
    if search_query:
        haystack = " ".join(
            [item["title"], item["source"], item["category"], item["description"], item["type"]]
        ).lower()
        if search_query not in haystack:
            continue
    filtered.append(item)

st.caption(f"Showing **{len(filtered)}** of **{len(RESOURCES)}** curated resources.")

if not filtered:
    st.info("No resources matched your filters. Try selecting 'All Categories' or clearing the search box.")
else:
    # Render in balanced 2-column responsive grid
    for i in range(0, len(filtered), 2):
        row_items = filtered[i : i + 2]
        cols = st.columns(2, gap="large")
        for col, res in zip(cols, row_items):
            tag_cls = "card-tag pink" if res["category"] == "Sustainable Digital Business" else "card-tag"
            with col:
                st.markdown(
                    f"""
                    <div class="resource-card" style="margin-bottom:1.1rem;">
                        <div>
                            <span class="{tag_cls}">{res["category"]}</span>
                            <span class="card-tag navy" style="margin-left:0.35rem;">{res["type"]}</span>
                            <h3 class="card-title" style="margin-top:0.35rem;">{res["title"]}</h3>
                            <p style="font-size:0.84rem; font-weight:600; color:#2563EB; margin:0 0 0.45rem 0;">
                                Source: {res["source"]}
                            </p>
                            <p class="card-body">{res["description"]}</p>
                        </div>
                        <a class="resource-btn" href="{res["url"]}" target="_blank" rel="noopener noreferrer">
                            Visit Official Resource ↗
                        </a>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

# ---------------------------------------------------------------------------
# EDITORIAL READING NOTES (BLOG-STYLE SYNTHESIS)
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Editorial Synthesis",
    title="How These Six Curation Themes Connect",
    lead="Brief academic commentary explaining why each category matters for Canadian digital society.",
)

with st.expander("1. Digital Inclusion & 2. Social Media Communities"):
    st.write(
        "Federal portals from ISED and policy analyses from The Dais show that closing Canada's "
        "digital divide requires both physical infrastructure (reaching 50/10 Mbps in rural and "
        "First Nations communities) and household affordability programs like Connecting Families. "
        "Meanwhile, Statistics Canada's CIUS data illustrates how widespread social media use "
        "coexists with rural–urban participation gaps."
    )

with st.expander("3. Online Safety & 4. Cultural Transformation"):
    st.write(
        "MediaSmarts and the Office of the Privacy Commissioner of Canada provide practical "
        "frameworks for evaluating online claims and safeguarding personal data, while UNESCO and "
        "open-access journals like First Monday situate algorithmic feeds and cultural "
        "representation within broader global media shifts."
    )

with st.expander("5. Emerging Technologies & 6. Sustainable Digital Business"):
    st.write(
        "As Canada develops risk-based AI governance frameworks (such as the AIDA companion "
        "principles) and circular economy strategies (highlighted by the Ellen MacArthur "
        "Foundation), emerging digital businesses like the conceptual FPINK model have an "
        "opportunity to embed accessibility, transparency, and sustainability into everyday "
        "digital commerce."
    )

render_footer()
