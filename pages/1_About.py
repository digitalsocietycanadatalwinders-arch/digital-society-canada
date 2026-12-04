"""
Page 2: About Digital Society Canada (pages/1_About.py)
"""

import streamlit as st

from data.ui import (
    IMAGES_DIR,
    get_icon_html,
    init_page,
    render_footer,
    render_section_header,
)

init_page(
    page_title="About | Digital Society Canada",
    page_icon="📘",
)

# ---------------------------------------------------------------------------
# PAGE HEADER
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="page-header-box">
        <h1>About Digital Society Canada</h1>
        <p>
            Understanding the purpose, academic scope, target communities, and learning outcomes behind
            our investigation of digital media and responsible innovation in Canada.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# PERSONAL INTRODUCTION
# ---------------------------------------------------------------------------
st.markdown(
    """
    <section class="creator-profile" aria-labelledby="creator-profile-title">
        <div class="creator-profile-heading">
            <span class="card-tag">Academic Profile</span>
            <h2 id="creator-profile-title">Meet the Creator </h2>
        </div>
        <div class="creator-profile-copy">
            <p>
                My name is Talwinder Singh Tiwana, and my Student ID is NF3001214. I am currently
                pursuing a Master of Arts in Digital Media and Global Communication. This website
                has been developed as part of my academic work to explore the social impacts of
                digital media, particularly digital inequality, social networking, online communities
                and cultural transformation in Canada.
            </p>
            <p>
                Through this website, I aim to explain how digital media influences people's access
                to information, communication, education, employment, cultural identity and social
                participation. I will present relevant discussions, examples, case studies and
                carefully curated learning resources to help visitors understand both the
                opportunities and challenges of digital society. My goal is to encourage digital
                inclusion, responsible online participation and greater awareness of the social
                consequences of emerging digital technologies.
            </p>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# 1. INTRODUCTION & PURPOSE OF THE RESEARCH
# ---------------------------------------------------------------------------
intro_col1, intro_col2 = st.columns([1.25, 1], gap="large")
with intro_col1:
    st.markdown(
        """
        <div class="editorial-card blue-top">
            <span class="card-tag">Website Introduction &amp; Purpose</span>
            <h3 class="card-title">Why We Built Digital Society Canada</h3>
            <p class="card-body">
                <strong>Digital Society Canada</strong> is an educational web platform developed for
                Lab 2: Website Development. Its core research focus is the <strong>Social Impacts of
                Digital Media in Canada</strong>—specifically digital inequality, social networking,
                cultural change, and the societal implications of emerging digital business models.<br><br>
                While digital platforms have transformed how Canadians learn, work, shop, and build
                communities, access and benefits are unevenly distributed. This website synthesises
                verified Canadian research from Statistics Canada, the CRTC, Innovation, Science and
                Economic Development Canada (ISED), the Office of the Auditor General, and public-interest
                organisations to connect empirical evidence with ethical digital design.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with intro_col2:
    img_path = IMAGES_DIR / "social_networking_communities.png"
    if img_path.exists():
        st.image(
            str(img_path),
            caption="Connecting communities safely through inclusive digital participation.",
            width="stretch",
        )

# ---------------------------------------------------------------------------
# 2. WEBSITE OBJECTIVES
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Project Goals",
    title="Website Objectives",
    lead="Four clear academic and public-education objectives guide the structure and content of this platform.",
)

icon_ineq = get_icon_html("inequality.svg", 24)
icon_net = get_icon_html("network.svg", 24)
icon_cult = get_icon_html("culture.svg", 24)
icon_shield = get_icon_html("shield.svg", 24)

st.markdown(
    f"""
    <div class="card-grid-2">
        <div class="editorial-card soft-bg">
            <div class="card-icon-wrap">{icon_ineq}</div>
            <h3 class="card-title">1. Raise Awareness of the Canadian Digital Divide</h3>
            <p class="card-body">
                Present verified national broadband and internet-adoption data showing how economic,
                geographic, and infrastructural barriers limit equal participation for low-income,
                rural, and Indigenous populations.
            </p>
        </div>
        <div class="editorial-card soft-bg">
            <div class="card-icon-wrap">{icon_net}</div>
            <h3 class="card-title">2. Analyse Social Media Opportunities &amp; Harms</h3>
            <p class="card-body">
                Examine how platforms like Instagram and Facebook foster community connection and
                civic dialogue while introducing challenges such as misinformation, cyberbullying,
                harassment, and social isolation.
            </p>
        </div>
        <div class="editorial-card soft-bg">
            <div class="card-icon-wrap">{icon_cult}</div>
            <h3 class="card-title">3. Evaluate Cultural Transformation &amp; Globalisation</h3>
            <p class="card-body">
                Explore how recommendation algorithms, influencer marketing, and viral global trends
                shape Canadian consumer behaviour, identity, and cultural representation.
            </p>
        </div>
        <div class="editorial-card soft-bg pink-top">
            <div class="card-icon-wrap pink">{icon_shield}</div>
            <h3 class="card-title">4. Model Responsible Digital Business Practices</h3>
            <p class="card-body">
                Demonstrate through the conceptual <strong>FPINK</strong> digital fashion case study how
                businesses can integrate accessibility, data privacy, inclusive representation, and
                sustainability.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# 3. IMPORTANCE OF DIGITAL INCLUSION FOR CANADIAN COMMUNITIES
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Equity & Communities",
    title="Importance of Digital Inclusion Across Canadian Communities",
    lead="Reliable connectivity is essential for education, employment, healthcare, and civic life—yet key communities still face systemic barriers.",
)

comm_col1, comm_col2 = st.columns([1, 1.3], gap="large")
with comm_col1:
    div_img = IMAGES_DIR / "digital_divide_canada.png"
    if div_img.exists():
        st.image(
            str(div_img),
            caption="Bridging connectivity barriers between urban hubs and rural or remote regions.",
            width="stretch",
        )
with comm_col2:
    st.markdown(
        """
        <div class="card-grid-3" style="margin-top:0;">
            <div class="editorial-card blue-top">
                <span class="card-tag">Low-Income Households</span>
                <h3 class="card-title">Affordability &amp; Device Barriers</h3>
                <p class="card-body">
                    High monthly broadband costs leave lower-income households disproportionately
                    disconnected or dependent on mobile-only plans, limiting online banking,
                    remote work, and academic study (Statistics Canada, CIUS 2022; The Dais).
                </p>
            </div>
            <div class="editorial-card navy-top">
                <span class="card-tag navy">Rural Communities</span>
                <h3 class="card-title">Infrastructure &amp; Speed Gaps</h3>
                <p class="card-body">
                    In 2022, <strong>91.9%</strong> of rural residents used the internet versus
                    <strong>95.1%</strong> in urban centres, and rural use of digital government
                    services lagged at <strong>70.2%</strong> vs. <strong>77.6%</strong> (StatCan CIUS).
                </p>
            </div>
            <div class="editorial-card pink-top">
                <span class="card-tag pink">Indigenous Populations</span>
                <h3 class="card-title">Urgent Connectivity Shortfalls</h3>
                <p class="card-body">
                    The Office of the Auditor General (2023) found that only <strong>42.9%</strong> of
                    households on First Nations reserves had access to Canada's minimum 50/10 Mbps
                    broadband standard, compared to <strong>99.3%</strong> in urban centres.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# 4. RESEARCH THEMES, AUDIENCE & LEARNING OUTCOMES (INTERACTIVE EXPLORER)
# ---------------------------------------------------------------------------
render_section_header(
    kicker="Academic Framework",
    title="Research Themes, Intended Audience & Learning Outcomes",
    lead="Explore how the project connects academic theory, Canadian empirical evidence, and practical web design.",
)

tab_themes, tab_audience, tab_outcomes = st.tabs(
    ["Research Themes", "Intended Audience", "Expected Learning Outcomes"]
)

with tab_themes:
    st.markdown(
        """
        <div class="card-grid-2">
            <div class="editorial-card">
                <h3 class="card-title">Theme A: Digital Inequality &amp; Infrastructure</h3>
                <p class="card-body">
                    Investigates how socioeconomic status, geography, and historical infrastructure
                    underinvestment shape internet access, connection speeds (50/10 Mbps), and digital
                    literacy across Canada.
                </p>
            </div>
            <div class="editorial-card">
                <h3 class="card-title">Theme B: Networked Publics &amp; Online Safety</h3>
                <p class="card-body">
                    Examines social networking as both a space for belonging and a vector for
                    misinformation, algorithmic polarization, cyberbullying, and mental well-being risks.
                </p>
            </div>
            <div class="editorial-card">
                <h3 class="card-title">Theme C: Cultural Change &amp; Algorithmic Consumption</h3>
                <p class="card-body">
                    Evaluates how global digital platforms, viral trends, and influencer economies
                    reshape Canadian cultural identity, visibility, and consumer behaviour.
                </p>
            </div>
            <div class="editorial-card pink-top">
                <h3 class="card-title">Theme D: Ethical Digital Entrepreneurship (FPINK)</h3>
                <p class="card-body">
                    Translates societal critique into constructive design by proposing how a digital
                    fashion model can embed inclusivity, privacy, and sustainability from the ground up.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with tab_audience:
    st.markdown(
        """
        <div class="card-grid-3">
            <div class="editorial-card soft-bg">
                <span class="card-tag">Primary Audience</span>
                <h3 class="card-title">University Students &amp; Educators</h3>
                <p class="card-body">
                    Students and lecturers in media studies, sociology, business, and computing seeking
                    clear Canadian data and applied ethical case studies.
                </p>
            </div>
            <div class="editorial-card soft-bg">
                <span class="card-tag">Secondary Audience</span>
                <h3 class="card-title">Digital Entrepreneurs &amp; Designers</h3>
                <p class="card-body">
                    Founders, UX designers, and e-commerce developers looking for actionable strategies on
                    accessible, privacy-preserving, and sustainable digital commerce.
                </p>
            </div>
            <div class="editorial-card soft-bg">
                <span class="card-tag">Community Readers</span>
                <h3 class="card-title">Canadian Citizens &amp; Advocates</h3>
                <p class="card-body">
                    Everyday internet users interested in understanding digital inclusion initiatives,
                    online misinformation safeguards, and consumer privacy rights in Canada.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with tab_outcomes:
    st.markdown(
        """
        <div class="callout-box">
            <div class="callout-title">Expected Learning Outcomes for Visitors</div>
            <ul style="margin: 0.4rem 0 0 1.2rem;">
                <li><strong>Evaluate Canadian Connectivity Gaps:</strong> Interpret official Statistics Canada, CRTC, and Auditor General metrics on urban, rural, low-income, and First Nations digital access.</li>
                <li><strong>Identify Online Risks &amp; Protections:</strong> Recognise how misinformation, cyberbullying, and algorithmic curation affect Canadian youth and vulnerable groups.</li>
                <li><strong>Connect Culture to Commerce:</strong> Understand how social media trends and globalised platforms influence consumer habits and cultural representation.</li>
                <li><strong>Apply Responsible Digital Design:</strong> Assess how conceptual models like FPINK balance commercial innovation with accessibility, data privacy, and environmental sustainability.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
nav_c1, nav_c2 = st.columns(2, gap="small")
with nav_c1:
    st.page_link("pages/2_Digital_Media.py", label="Next: Digital Media & Social Transformation →", width="stretch")
with nav_c2:
    st.page_link("pages/3_FPINK_Case_Study.py", label="Jump to: FPINK Case Study →", width="stretch")

render_footer()
