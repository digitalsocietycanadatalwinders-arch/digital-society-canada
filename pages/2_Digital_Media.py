"""
Page 3: Digital Media and Social Transformation (pages/2_Digital_Media.py)
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data.statistics import (
    BROADBAND_COVERAGE_DATA,
    FEDERAL_TARGETS,
    INTERNET_USAGE_DATA,
    YOUTH_MEDIA_DATA,
)
from data.ui import IMAGES_DIR, init_page, render_footer, render_section_header

init_page(
    page_title="Digital Media & Social Transformation | Digital Society Canada",
    page_icon="🌐",
)

# ---------------------------------------------------------------------------
# PAGE HEADER
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="page-header-box">
        <h1>How Digital Media Shapes Canadian Society</h1>
        <p>
            An evidence-based educational exploration of Canada's digital divide, social networking
            communities, cultural transformation, and emerging digital technologies.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Interactive Section Quick-Jump Notice
st.markdown(
    """
    <div class="callout-box neutral">
        <div class="callout-title">Academic Evidence Standard</div>
        <p style="margin:0; font-size:0.92rem;">
            This page distinguishes clearly between <strong>verified Canadian statistics</strong>
            (Statistics Canada CIUS 2022, CRTC/ISED connectivity reporting, Office of the Auditor
            General 2023), <strong>empirical research findings</strong>, and <strong>general
            sociological explanations</strong>.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# SECTION 1: UNDERSTANDING THE DIGITAL DIVIDE
# ===========================================================================
render_section_header(
    kicker="Section 1",
    title="Understanding the Digital Divide in Canada",
    lead=(
        "The digital divide refers to unequal access to reliable high-speed internet, affordable "
        "devices, and the digital literacy needed to participate fully in society."
    ),
)

s1_col1, s1_col2 = st.columns([1.2, 1], gap="large")
with s1_col1:
    st.markdown(
        """
        <div class="editorial-card blue-top">
            <span class="card-tag">Verified Research &amp; Structural Context</span>
            <h3 class="card-title">Economic, Geographic &amp; Literacy Barriers</h3>
            <p class="card-body">
                Although <strong>95% of Canadians aged 15 and older</strong> used the internet in 2022
                and <strong>94%</strong> had home internet access (Statistics Canada, CIUS 2022), an
                estimated <strong>1.8 million Canadians</strong> remained non-users—disproportionately
                seniors, people living alone, individuals outside the labour force, and rural residents.<br><br>
                <strong>Key drivers of Canada's digital divide include:</strong>
                <ul>
                    <li><strong>Economic Barriers &amp; Affordability:</strong> High monthly broadband
                    prices push low-income households toward mobile-only connections or disconnection,
                    restricting online banking, homework, and remote job applications (StatCan; The Dais).</li>
                    <li><strong>Digital Literacy:</strong> Access alone is insufficient without skills to
                    navigate e-government portals, evaluate sources, and protect personal data.</li>
                    <li><strong>Rural &amp; Remote Connectivity:</strong> Long distances and terrain raise
                    fibre deployment costs; in 2022, rural internet adoption (<strong>91.9%</strong>) and
                    digital government usage (<strong>70.2%</strong>) trailed urban rates (<strong>95.1%</strong>
                    and <strong>77.6%</strong>).</li>
                    <li><strong>Indigenous Community Connectivity:</strong> The Office of the Auditor
                    General (2023) reported only <strong>42.9%</strong> of households on First Nations
                    reserves had access to Canada's minimum <strong>50/10 Mbps</strong> speed target,
                    compared to <strong>99.3%</strong> in urban areas.</li>
                </ul>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s1_col2:
    div_img = IMAGES_DIR / "digital_divide_canada.png"
    if div_img.exists():
        st.image(
            str(div_img),
            caption="Fibre-optic and satellite links bridging urban and rural/northern Canada.",
            width="stretch",
        )
    st.markdown(
        """
        <div class="callout-box" style="margin-top:0.85rem;">
            <div class="callout-title">Educational &amp; Employment Consequences</div>
            <p style="margin:0; font-size:0.92rem;">
                Students without stable 50/10 Mbps broadband struggle with video classes, cloud
                assignments, and research. Workers face barriers to remote employment, online job
                portals, skills training, and small-business e-commerce—compounding regional and
                socioeconomic inequalities.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Interactive Broadband & Target Charts
chart_s1_left, chart_s1_right = st.columns(2, gap="large")
with chart_s1_left:
    df_bb = pd.DataFrame(BROADBAND_COVERAGE_DATA)
    fig_bb = px.bar(
        df_bb,
        x="Community Group",
        y=["Access (%)", "Unserved (%)"],
        barmode="stack",
        title="50/10 Mbps Broadband Availability vs. Unserved Share (%)",
        color_discrete_map={"Access (%)": "#2563EB", "Unserved (%)": "#F2A7C6"},
    )
    fig_bb.update_layout(
        height=340,
        margin=dict(l=10, r=10, t=45, b=20),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F5F7FA",
        legend_title_text="Status",
        xaxis_title="",
        yaxis_title="Share of Households (%)",
        font=dict(family="Inter, sans-serif", color="#263238"),
    )
    st.plotly_chart(fig_bb, width="stretch")

with chart_s1_right:
    df_tgt = pd.DataFrame(FEDERAL_TARGETS)
    fig_tgt = px.line(
        df_tgt,
        x="Year",
        y="Share (%)",
        markers=True,
        text="Share (%)",
        title="Observed 50+ Mbps Home Speeds & Federal 2026–2030 Targets",
    )
    fig_tgt.update_traces(
        line=dict(color="#14213D", width=3),
        marker=dict(size=10, color="#2563EB"),
        texttemplate="%{text:.0f}%",
        textposition="top center",
    )
    fig_tgt.update_layout(
        height=340,
        margin=dict(l=10, r=10, t=45, b=20),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F5F7FA",
        yaxis=dict(range=[60, 108], title="Households (%)"),
        xaxis_title="",
        font=dict(family="Inter, sans-serif", color="#263238"),
    )
    st.plotly_chart(fig_tgt, width="stretch")

with st.expander("View Underlying Urban vs. Rural Usage Data (Statistics Canada CIUS 2022)"):
    st.dataframe(pd.DataFrame(INTERNET_USAGE_DATA), width="stretch", hide_index=True)

# ===========================================================================
# SECTION 2: SOCIAL NETWORKING AND ONLINE COMMUNITIES
# ===========================================================================
render_section_header(
    kicker="Section 2",
    title="Social Networking and Online Communities",
    lead=(
        "Platforms like Instagram and Facebook reshape how Canadians communicate, build civic "
        "communities, consume news, and navigate online harms."
    ),
)

s2_col1, s2_col2 = st.columns([1, 1.2], gap="large")
with s2_col1:
    soc_img = IMAGES_DIR / "social_networking_communities.png"
    if soc_img.exists():
        st.image(
            str(soc_img),
            caption="Online communities, shared media feeds, and digital safety verification.",
            width="stretch",
        )
    df_youth = pd.DataFrame(YOUTH_MEDIA_DATA)
    fig_y = go.Figure()
    fig_y.add_trace(
        go.Bar(
            name="Youth (Ages 15–24)",
            x=df_youth["Metric"],
            y=df_youth["Youth (15–24)"],
            marker_color="#2563EB",
            text=df_youth["Youth (15–24)"].astype(str) + "%",
            textposition="outside",
        )
    )
    comparison_vals = [18, 70, 59]
    fig_y.add_trace(
        go.Bar(
            name="Older Adults / National Avg.",
            x=df_youth["Metric"],
            y=comparison_vals,
            marker_color="#14213D",
            text=[f"{v}%" for v in comparison_vals],
            textposition="outside",
        )
    )
    fig_y.update_layout(
        barmode="group",
        height=330,
        margin=dict(l=10, r=10, t=45, b=20),
        title="Canadian Youth vs. Adult/National Media Indicators (StatCan)",
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#F5F7FA",
        yaxis=dict(range=[0, 100], title="Percentage (%)"),
        font=dict(family="Inter, sans-serif", color="#263238"),
    )
    st.plotly_chart(fig_y, width="stretch")

with s2_col2:
    st.markdown(
        """
        <div class="card-grid-2" style="margin-top:0;">
            <div class="editorial-card blue-top">
                <span class="card-tag">Opportunities &amp; Belonging</span>
                <h3 class="card-title">Instagram, Facebook &amp; Community Participation</h3>
                <p class="card-body">
                    In 2022, <strong>91% of Canadians aged 15–24</strong> actively used social
                    networking sites (Statistics Canada). Platforms such as <strong>Facebook</strong>
                    (neighbourhood groups, local mutual aid, community events) and
                    <strong>Instagram</strong> (visual storytelling, creator networks, small-business
                    storefronts) accelerate information sharing and sustain social connectivity across
                    distant regions.
                </p>
            </div>
            <div class="editorial-card pink-top">
                <span class="card-tag pink">Information Integrity</span>
                <h3 class="card-title">Misinformation &amp; Algorithmic News</h3>
                <p class="card-body">
                    Statistics Canada (2022–2023) found that <strong>62% of youth aged 15–24</strong>
                    rely on social media for news (compared to <strong>18%</strong> of older adults),
                    and <strong>84% of youth</strong> encountered information they suspected was false
                    or misleading (vs. <strong>70%</strong> nationally). Yet only <strong>41%</strong>
                    of youth reported high concern—underscoring the need for media literacy.
                </p>
            </div>
            <div class="editorial-card navy-top">
                <span class="card-tag navy">Online Safety</span>
                <h3 class="card-title">Cyberbullying &amp; Online Harassment</h3>
                <p class="card-body">
                    Statistics Canada research (Hango, 2023) highlights that cybervictimization peaks
                    in adolescence and young adulthood, with disproportionate harm affecting
                    <strong>girls and young women, 2SLGBTQIA+ youth, Indigenous youth, and youth
                    with disabilities</strong> (who are nearly three times as likely to encounter online
                    hate content).
                </p>
            </div>
            <div class="editorial-card">
                <span class="card-tag">Well-Being</span>
                <h3 class="card-title">Social Isolation Paradox</h3>
                <p class="card-body">
                    While active messaging and supportive peer groups reduce loneliness for isolated
                    individuals, passive scrolling, curated social comparison, and late-night screen
                    habits can intensify anxiety, sleep disruption, and feelings of social isolation.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ===========================================================================
# SECTION 3: CULTURAL TRANSFORMATION
# ===========================================================================
render_section_header(
    kicker="Section 3",
    title="Cultural Transformation and Globalisation",
    lead=(
        "Recommendation algorithms, influencer marketing, and viral global networks continually "
        "reshape consumer behaviour, social attitudes, and cultural representation in Canada."
    ),
)

s3_col1, s3_col2 = st.columns([1.2, 1], gap="large")
with s3_col1:
    st.markdown(
        """
        <div class="editorial-card soft-bg">
            <span class="card-tag">Cultural Dynamics</span>
            <h3 class="card-title">Algorithms, Influencers, Viral Trends &amp; Globalisation</h3>
            <p class="card-body">
                Digital media does not merely transmit culture—it actively curates and amplifies it:
                <ul>
                    <li><strong>Social Media Algorithms:</strong> Automated feeds prioritise high-engagement
                    visuals and short-form video, accelerating micro-trends and shaping what users see as
                    socially normative.</li>
                    <li><strong>Influencer Marketing &amp; Consumer Behaviour:</strong> Creators blend
                    personal storytelling with product endorsements, transforming how young Canadians
                    discover clothing, lifestyle goods, and civic causes.</li>
                    <li><strong>Viral Trends &amp; Globalisation:</strong> Cross-border platforms diffuse
                    music, fashion, slang, and activism worldwide within hours, connecting Canadian
                    diasporas and youth to global movements.</li>
                    <li><strong>Cultural Representation:</strong> Independent creators can challenge
                    narrow mainstream media stereotypes by amplifying Indigenous, Black, racialised,
                    neurodiverse, and regional Canadian voices.</li>
                </ul>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with s3_col2:
    cult_img = IMAGES_DIR / "cultural_transformation.png"
    if cult_img.exists():
        st.image(
            str(cult_img),
            caption="Global digital streams shaping cultural representation, arts, and consumer trends.",
            width="stretch",
        )

pos_col, neg_col = st.columns(2, gap="large")
with pos_col:
    st.markdown(
        """
        <div class="editorial-card blue-top">
            <span class="card-tag">Positive Cultural Impacts</span>
            <h3 class="card-title">Empowerment, Diversity &amp; Creative Exchange</h3>
            <p class="card-body">
                • Lower barriers for underrepresented artists, Indigenous storytellers, and small
                local creators to reach global audiences.<br>
                • Greater visibility for diverse body types, languages, and cultural identities.<br>
                • Rapid mobilisation around social justice, environmental awareness, and ethical
                consumer choices.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with neg_col:
    st.markdown(
        """
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Negative Cultural Pressures</span>
            <h3 class="card-title">Homogenisation, Hyper-Consumption &amp; Filter Bubbles</h3>
            <p class="card-body">
                • Algorithmic homogenisation favouring dominant global aesthetics over local cultural
                traditions.<br>
                • Viral micro-trend cycles and targeted influencer ads driving impulsive purchasing
                and fast-fashion waste.<br>
                • Echo chambers and polarised identity dynamics amplified by outrage-rewarding feeds.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ===========================================================================
# SECTION 4: DIGITAL MEDIA AND THE FUTURE
# ===========================================================================
render_section_header(
    kicker="Section 4",
    title="Digital Media and Canada's Connected Future",
    lead=(
        "Navigating artificial intelligence, personalised digital ecosystems, and equitable "
        "participation over the next decade."
    ),
)

fut_col1, fut_col2 = st.columns([1.1, 1.15], gap="large")
with fut_col1:
    fut_img = IMAGES_DIR / "emerging_ai_future.png"
    if fut_img.exists():
        st.image(
            str(fut_img),
            caption="Four pillars for Canada's equitable and responsible digital future.",
            width="stretch",
        )
with fut_col2:
    st.markdown(
        """
        <div class="editorial-card navy-top">
            <span class="card-tag navy">Emerging Technologies &amp; Policy</span>
            <h3 class="card-title">AI, Personalisation &amp; Future Canadian Challenges</h3>
            <p class="card-body">
                <ul>
                    <li><strong>Artificial Intelligence &amp; Synthetic Media:</strong> Generative AI
                    accelerates content creation, translation, and accessibility tools—yet also
                    increases deepfake scams and automated misinformation, prompting federal governance
                    efforts such as Canada's Artificial Intelligence and Data Act (AIDA) framework.</li>
                    <li><strong>Personalised Digital Experiences:</strong> Adaptive learning, telehealth,
                    and tailored e-commerce can improve convenience, provided algorithmic profiling
                    respects user consent and privacy.</li>
                    <li><strong>Future of Online Communities:</strong> Shifts toward smaller,
                    moderated interest spaces and verified local networks aim to counter toxicity.</li>
                    <li><strong>Digital Inclusion &amp; Participation:</strong> Reaching Canada's
                    <strong>100% 50/10 Mbps target by 2030</strong> via fibre and Low-Earth-Orbit
                    satellites must pair infrastructure with affordable pricing and lifelong digital
                    literacy.</li>
                </ul>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.page_link(
    "pages/3_FPINK_Case_Study.py",
    label="Next: See How FPINK Applies These Principles in Digital Fashion →",
    width="stretch",
)

render_footer()
