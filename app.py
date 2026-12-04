"""
Digital Society Canada — Home Page (app.py)
University Assignment: Lab 2 — Website Development
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from data.statistics import BROADBAND_COVERAGE_DATA, HEADLINE_STATS
from data.ui import (
    IMAGES_DIR,
    VIDEOS_DIR,
    get_icon_html,
    get_image_base64,
    init_page,
    render_footer,
    render_section_header,
)

init_page(
    page_title="Digital Society Canada | Connected World & Responsible Innovation",
    page_icon="🇨🇦",
)

# ---------------------------------------------------------------------------
# 1. HERO SECTION (with custom Canada connectivity visual background)
# ---------------------------------------------------------------------------
hero_b64 = get_image_base64("hero_canada_connectivity.png")
hero_bg_style = (
    f"background-image: linear-gradient(105deg, rgba(20, 33, 61, 0.94) 0%, "
    f"rgba(20, 33, 61, 0.82) 55%, rgba(37, 99, 235, 0.48) 100%), url('{hero_b64}');"
    "background-size: cover; background-position: center;"
    if hero_b64
    else ""
)

st.markdown(
    f"""
    <section class="hero-banner" style="{hero_bg_style}">
        <span class="hero-eyebrow">Canadian Digital Media Research &amp; Case Study</span>
        <h1 class="hero-title">Digital Society Canada – Understanding Our Connected World</h1>
        <p class="hero-subtitle">
            <strong>Exploring Digital Inequality, Social Networking, Cultural Transformation and
            Responsible Digital Innovation.</strong><br><br>
            This website investigates how digital media and internet infrastructure shape everyday
            life across Canada—highlighting unequal connectivity among low-income, rural, and
            Indigenous communities while examining how conceptual platforms like <strong>FPINK</strong>
            can advance inclusive, privacy-conscious, and sustainable digital business practices.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

# Hero Call-to-Action Buttons
cta_col1, cta_col2, cta_col3, cta_col4 = st.columns(4, gap="small")
with cta_col1:
    st.page_link("pages/1_About.py", label="About the Research →", width="stretch")
with cta_col2:
    st.page_link("pages/2_Digital_Media.py", label="Explore Digital Media →", width="stretch")
with cta_col3:
    st.page_link("pages/3_FPINK_Case_Study.py", label="View FPINK Case Study →", width="stretch")
with cta_col4:
    st.page_link("pages/4_Blog_Resources.py", label="Browse Resources →", width="stretch")

# ---------------------------------------------------------------------------
# 2. WHY DIGITAL MEDIA MATTERS IN CANADIAN SOCIETY
# ---------------------------------------------------------------------------
render_section_header(
    kicker="National Context",
    title="Why Digital Media Matters in Canadian Society",
    lead=(
        "High-speed internet and digital platforms now serve as core civic, educational, "
        "economic, and cultural infrastructure across Canada."
    ),
)

imp_col1, imp_col2 = st.columns([1.25, 1], gap="large")
with imp_col1:
    st.markdown(
        """
        <div class="editorial-card soft-bg blue-top">
            <span class="card-tag">Research Overview</span>
            <h3 class="card-title">Opportunity Alongside Persistent Inequality</h3>
            <p class="card-body">
                Across Canada, <strong>95% of residents aged 15 and older</strong> used the internet in
                2022 (Statistics Canada, CIUS 2022). Digital platforms enable remote learning,
                telehealth, government services, small-business entrepreneurship, and vibrant cultural
                exchange across vast geographic distances.<br><br>
                Yet connectivity and participation are not shared equally. Geographic isolation,
                broadband affordability barriers, uneven digital literacy, algorithmic amplification,
                and online harassment disproportionately affect <strong>low-income households, rural
                towns, and Indigenous communities</strong>. Understanding both the social benefits and
                structural divides of digital media is essential for building an equitable Canadian
                digital society.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with imp_col2:
    hero_img_path = IMAGES_DIR / "digital_divide_canada.png"
    if hero_img_path.exists():
        st.image(
            str(hero_img_path),
            caption="Bridging urban and rural/remote connectivity across Canada (Editorial Illustration).",
            width="stretch",
        )

# ---------------------------------------------------------------------------
# 3. FOUR CORE RESEARCH THEME CARDS
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Core Themes",
    title="Four Pillars of Digital Society Canada",
    lead="Structured research themes connecting Canadian connectivity evidence with responsible digital design.",
)

icon_ineq = get_icon_html("inequality.svg", 24)
icon_net = get_icon_html("network.svg", 24)
icon_cult = get_icon_html("culture.svg", 24)
icon_inno = get_icon_html("innovation.svg", 24)

st.markdown(
    f"""
    <div class="card-grid-4">
        <div class="editorial-card blue-top">
            <div class="card-icon-wrap">{icon_ineq}</div>
            <h3 class="card-title">Digital Inequality and Access</h3>
            <p class="card-body">
                Examines Canada's urban–rural broadband gap, affordability challenges for low-income
                households, First Nations reserve connectivity shortfalls, and digital literacy barriers.
            </p>
        </div>
        <div class="editorial-card blue-top">
            <div class="card-icon-wrap">{icon_net}</div>
            <h3 class="card-title">Social Networking and Online Communities</h3>
            <p class="card-body">
                Investigates how platforms like Instagram and Facebook foster community participation
                while introducing risks of misinformation, cyberbullying, and social isolation.
            </p>
        </div>
        <div class="editorial-card navy-top">
            <div class="card-icon-wrap">{icon_cult}</div>
            <h3 class="card-title">Cultural Transformation and Globalisation</h3>
            <p class="card-body">
                Analyses how algorithms, influencer culture, and viral global trends reshape consumer
                habits, social attitudes, and diverse cultural representation in Canada.
            </p>
        </div>
        <div class="editorial-card pink-top">
            <div class="card-icon-wrap pink">{icon_inno}</div>
            <h3 class="card-title">Responsible Digital Innovation</h3>
            <p class="card-body">
                Demonstrates through the conceptual FPINK case study how e-commerce can prioritize
                accessibility, privacy protection, inclusion, and sustainable consumption.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# 4. VERIFIED CANADIAN DIGITAL ACCESS STATISTICS
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Verified Evidence",
    title="Key Canadian Digital Access & Participation Statistics",
    lead="Official figures from Statistics Canada (CIUS 2022), CRTC/ISED connectivity reporting, and the Office of the Auditor General (2023).",
)

stat_cards_html = '<div class="card-grid-4">'
for item in HEADLINE_STATS:
    stat_cards_html += f"""
    <div class="stat-card">
        <div class="stat-value">{item["value"]}</div>
        <div class="stat-label">{item["label"]}</div>
        <div class="stat-delta">{item["delta"]}</div>
        <div class="stat-source">Source: {item["source"]}</div>
    </div>
    """
stat_cards_html += "</div>"
st.markdown(stat_cards_html, unsafe_allow_html=True)

chart_col, insight_col = st.columns([1.4, 1], gap="large")
with chart_col:
    df_broadband = pd.DataFrame(BROADBAND_COVERAGE_DATA)
    fig = px.bar(
        df_broadband,
        x="Access (%)",
        y="Community Group",
        orientation="h",
        text="Access (%)",
        color="Access (%)",
        color_continuous_scale=["#F2A7C6", "#2563EB", "#14213D"],
        title="Access to Minimum 50/10 Mbps Broadband in Canada (%)",
    )
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(
        height=320,
        margin=dict(l=10, r=40, t=45, b=15),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F5F7FA",
        coloraxis_showscale=False,
        xaxis=dict(range=[0, 112], title="Households with Access (%)"),
        yaxis=dict(title="", categoryorder="total ascending"),
        font=dict(family="Inter, sans-serif", color="#263238"),
    )
    st.plotly_chart(fig, width="stretch")

with insight_col:
    st.markdown(
        """
        <div class="callout-box neutral">
            <div class="callout-title">Understanding the Connectivity Gap</div>
            <p style="margin:0; font-size:0.93rem;">
                While urban centres achieve <strong>99.3%</strong> availability for Canada's 50/10 Mbps
                universal broadband benchmark, rural and remote communities trail significantly, and
                only <strong>42.9% of households on First Nations reserves</strong> met that standard
                in the 2023 Office of the Auditor General audit.<br><br>
                Federal initiatives—including the <strong>Universal Broadband Fund</strong> and
                <strong>CRTC Broadband Fund</strong>—target <strong>98% coverage by 2026</strong> and
                <strong>100% by 2030</strong>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    video_path = VIDEOS_DIR / "digital_society_overview.mp4"
    if video_path.exists():
        st.caption("Quick 12-Second Visual Overview: Digital Society Canada")
        st.video(str(video_path))

# ---------------------------------------------------------------------------
# 5. CAPSTONE CASE STUDY SPOTLIGHT: FPINK
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Capstone Case Study",
    title="Introducing FPINK – A Conceptual Digital Fashion Business Model",
    lead=(
        "Connecting digital media theory to practice through an ethical, inclusive, and "
        "sustainable e-commerce concept."
    ),
    pink=True,
)

fp_col1, fp_col2 = st.columns([1, 1.25], gap="large")
with fp_col1:
    fp_img = IMAGES_DIR / "fpink_digital_fashion.png"
    if fp_img.exists():
        st.image(
            str(fp_img),
            caption="Conceptual FPINK storefront: inclusive representation, accessible UI, and sustainable design.",
            width="stretch",
        )
with fp_col2:
    st.markdown(
        """
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Proposed Business Model</span>
            <h3 class="card-title">Fashion Meets Digital Inclusion &amp; Responsibility</h3>
            <p class="card-body">
                <strong>FPINK</strong> is examined on this platform as a <strong>proposed conceptual
                digital fashion business model</strong> designed for Canada's digital economy. Rather
                than following fast-fashion patterns driven by opaque data tracking and impulsive
                overconsumption, the FPINK concept explores how digital commerce can generate positive
                social value.<br><br>
                Key proposed pillars include <strong>accessible web design</strong> for users with
                diverse abilities and lower-bandwidth connections, <strong>inclusive sizing and
                cultural representation</strong>, <strong>privacy-first customer data practices</strong>,
                and <strong>transparent sustainability disclosures</strong> that empower thoughtful
                consumer choices.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.page_link(
        "pages/3_FPINK_Case_Study.py",
        label="Explore Full FPINK Case Study & Impact Analysis →",
        width="stretch",
    )

# ---------------------------------------------------------------------------
# 6. BOTTOM CALL TO ACTION & FOOTER
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="callout-box" style="margin-top: 2rem;">
        <div class="callout-title">Continue Your Exploration</div>
        <p style="margin: 0;">
            Use the navigation bar above to read our <strong>About</strong> page for research
            objectives, dive into <strong>Digital Media</strong> for detailed Canadian data and
            societal analysis, review the <strong>FPINK Case Study</strong>, or filter verified
            reports and educational videos in <strong>Blog &amp; Resources</strong>.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

render_footer()
