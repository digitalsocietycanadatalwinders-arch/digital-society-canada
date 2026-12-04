"""
Page 4: Case Study – FPINK (pages/3_FPINK_Case_Study.py)
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from data.ui import (
    IMAGES_DIR,
    get_icon_html,
    init_page,
    render_footer,
    render_section_header,
)

init_page(
    page_title="FPINK Case Study | Digital Society Canada",
    page_icon="👗",
)

# ---------------------------------------------------------------------------
# PAGE HEADER (Strategic Soft Pink Accent)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="page-header-box fpink-accent">
        <h1>FPINK – Digital Fashion and Social Impact</h1>
        <p>
            Connecting the Capstone Project to the wider social impacts of digital media:
            accessibility, inclusive representation, customer data privacy, and sustainable consumption.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="callout-box pink">
        <div class="callout-title">Conceptual Case Study Notice</div>
        <p style="margin:0; font-size:0.93rem;">
            <strong>FPINK is examined here as a proposed, conceptual digital fashion business model</strong>
            designed for academic analysis within Canada's digital economy. All business strategies
            and anticipated social benefits below represent <em>proposed design goals and expected
            social impacts</em> rather than empirically verified commercial outcomes.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# SECTION 1: INTRODUCTION TO FPINK
# ===========================================================================
render_section_header(
    kicker="Section 1 · Capstone Concept",
    title="Introduction to the Proposed FPINK Digital Fashion Model",
    lead=(
        "How an ethical, digital-first apparel concept connects directly to Canada's digital "
        "inclusion, consumer trust, and sustainability debates."
    ),
    pink=True,
)

s1_col1, s1_col2 = st.columns([1.2, 1], gap="large")
with s1_col1:
    st.markdown(
        """
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Proposed Business Model</span>
            <h3 class="card-title">Reimagining Digital Fashion for the Canadian Economy</h3>
            <p class="card-body">
                E-commerce and social commerce play a major role in Canada's digital economy, yet
                conventional online fashion platforms frequently reproduce wider digital society
                problems: inaccessible interfaces, narrow beauty standards, invasive behavioural
                tracking, and algorithmically driven overconsumption.<br><br>
                As a proposed digital fashion business model, <strong>FPINK</strong> envisions a
                Canadian-oriented online apparel platform built around <strong>human-centred UX,
                inclusive cultural and body representation, transparent sourcing, and privacy-first
                engagement</strong>. By linking online retail directly to digital media responsibility,
                FPINK serves as a practical capstone model demonstrating how commercial innovation can
                align with social equity.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with s1_col2:
    fp_img = IMAGES_DIR / "fpink_digital_fashion.png"
    if fp_img.exists():
        st.image(
            str(fp_img),
            caption="Conceptual FPINK storefront combining inclusive styling, accessible UI, and circular design.",
            width="stretch",
        )

# ===========================================================================
# SECTION 2: POSITIVE SOCIAL IMPACTS
# ===========================================================================
render_section_header(
    kicker="Section 2 · Expected Opportunities",
    title="Potential Positive Social Impacts of FPINK",
    lead="How a thoughtfully designed digital fashion platform could widen participation and empower consumers.",
    pink=True,
)

st.markdown(
    """
    <div class="card-grid-3">
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Access &amp; Usability</span>
            <h3 class="card-title">Consumer Accessibility &amp; Digital Inclusion</h3>
            <p class="card-body">
                24/7 online access allows Canadians in smaller towns or with mobility constraints to
                browse apparel independently, while lightweight, screen-reader-friendly pages reduce
                barriers on slower rural connections.
            </p>
        </div>
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Representation</span>
            <h3 class="card-title">Inclusive Fashion &amp; Cultural Diversity</h3>
            <p class="card-body">
                Showcasing extended sizing, adaptive garment options, and culturally diverse models
                challenges exclusionary fashion norms and affirms Canada's multicultural communities.
            </p>
        </div>
        <div class="editorial-card pink-top">
            <span class="card-tag pink">Participation</span>
            <h3 class="card-title">Consumer Empowerment &amp; Engagement</h3>
            <p class="card-body">
                Clear garment measurements, verified fit feedback, and transparent material origins
                empower shoppers to make informed, confident choices rather than impulse buys.
            </p>
        </div>
    </div>
    <div class="card-grid-2">
        <div class="editorial-card soft-bg">
            <h3 class="card-title">Opportunities for Small Fashion Businesses</h3>
            <p class="card-body">
                A collaborative digital marketplace model can lower overhead for independent Canadian
                and Indigenous designers—connecting local makers to national consumers without costly
                physical retail leases.
            </p>
        </div>
        <div class="editorial-card soft-bg">
            <h3 class="card-title">Constructive Digital Consumer Engagement</h3>
            <p class="card-body">
                Community styling guides, repair tutorials, and co-design polls transform passive
                scrolling into participatory, value-driven digital engagement.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# SECTION 3: POTENTIAL NEGATIVE SOCIAL IMPACTS
# ===========================================================================
render_section_header(
    kicker="Section 3 · Critical Risk Assessment",
    title="Potential Negative Social Impacts & Challenges",
    lead="Evaluating risks that any digital fashion platform must proactively address to avoid deepening social harms.",
)

st.markdown(
    """
    <div class="card-grid-4">
        <div class="editorial-card navy-top">
            <span class="card-tag navy">Inequality</span>
            <h3 class="card-title">Digital Inequality &amp; Affordability</h3>
            <p class="card-body">
                Online-only shopping excludes Canadians lacking reliable broadband, payment cards, or
                digital literacy, while ethical production costs can create price affordability
                barriers for low-income shoppers.
            </p>
        </div>
        <div class="editorial-card navy-top">
            <span class="card-tag navy">Privacy &amp; Security</span>
            <h3 class="card-title">Customer Data Privacy &amp; Security</h3>
            <p class="card-body">
                E-commerce platforms collect sensitive sizing, location, and payment data; weak
                safeguards expose consumers to breaches, fraud, and third-party tracking risks.
            </p>
        </div>
        <div class="editorial-card navy-top">
            <span class="card-tag navy">Marketing Ethics</span>
            <h3 class="card-title">Personalised Ads &amp; Overconsumption</h3>
            <p class="card-body">
                Aggressive algorithmic retargeting, scarcity timers, and influencer hype can pressure
                young consumers into excessive consumption and financial strain.
            </p>
        </div>
        <div class="editorial-card navy-top">
            <span class="card-tag navy">Environment</span>
            <h3 class="card-title">Fashion Waste &amp; Return Emissions</h3>
            <p class="card-body">
                High online return rates, single-use packaging, and short-lived micro-trends
                contribute significantly to textile landfill waste and shipping emissions.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===========================================================================
# SECTION 4: RESPONSIBLE BUSINESS STRATEGIES
# ===========================================================================
render_section_header(
    kicker="Section 4 · Proposed Design Solutions",
    title="Responsible Business Strategies for FPINK",
    lead="Concrete design, governance, and sustainability practices proposed to mitigate risks.",
    pink=True,
)

strat_col1, strat_col2 = st.columns([1, 1.3], gap="large")
with strat_col1:
    sust_img = IMAGES_DIR / "fpink_sustainable_impact.png"
    if sust_img.exists():
        st.image(
            str(sust_img),
            caption="Proposed FPINK pillars: accessibility, privacy, circularity, and inclusive representation.",
            width="stretch",
        )
with strat_col2:
    st.markdown(
        """
        <div class="editorial-card soft-bg">
            <h3 class="card-title">Six Actionable Commitments</h3>
            <ol style="margin:0.4rem 0 0 1.2rem; line-height:1.75;">
                <li><strong>Improve Website Accessibility:</strong> Follow WCAG contrast, alt-text,
                keyboard navigation, and low-bandwidth image compression so users across rural and
                assistive environments can shop smoothly.</li>
                <li><strong>Provide Transparent Product Information:</strong> Publish clear fabric
                composition, supplier origin, care instructions, and accurate size-fit guides to cut
                return waste.</li>
                <li><strong>Protect Customer Information:</strong> Adopt privacy-by-design aligned
                with Canada's Office of the Privacy Commissioner (OPC) guidance—minimal data
                collection, plain-language consent, and encrypted checkout.</li>
                <li><strong>Support Inclusive Representation:</strong> Feature diverse ages, body
                shapes, skin tones, and adaptive styles across all product photography.</li>
                <li><strong>Encourage Sustainable Consumption:</strong> Offer garment repair guides,
                circular resale/take-back credits, and durable capsule collections (aligned with
                Ellen MacArthur Foundation circular fashion principles).</li>
                <li><strong>Promote Responsible Digital Marketing:</strong> Avoid manipulative dark
                patterns, deceptive countdowns, and undisclosed influencer sponsorships.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ===========================================================================
# SECTION 5: EXPECTED SOCIAL IMPACT SUMMARY (VISUAL MATRIX)
# ===========================================================================
render_section_header(
    kicker="Section 5 · Expected Impact Summary",
    title="Visual Summary: Expected Positive Impacts vs. Mitigated Challenges",
    lead=(
        "Conceptual synthesis illustrating how proposed FPINK strategies align social value "
        "objectives with risk controls (conceptual model targets, not measured outcomes)."
    ),
    pink=True,
)

icon_acc = get_icon_html("innovation.svg", 22)
icon_priv = get_icon_html("shield.svg", 22)
icon_sust = get_icon_html("sustainability.svg", 22)

impact_dims = [
    "Accessibility & Low-Bandwidth UX",
    "Inclusive & Cultural Representation",
    "Customer Data Privacy & Security",
    "Sustainable Consumption & Waste Reduction",
    "Support for Small Canadian Designers",
    "Ethical Marketing & Ad Transparency",
]

# Conceptual alignment scores (1-10) illustrating expected priority focus vs. unmitigated industry risk
df_impact = pd.DataFrame(
    {
        "Dimension": impact_dims,
        "Conventional Fast-Fashion E-Commerce Risk": [7, 8, 8, 9, 6, 8],
        "Proposed FPINK Responsibility Priority": [9, 9, 10, 9, 8, 9],
    }
)

fig_fp = go.Figure()
fig_fp.add_trace(
    go.Bar(
        name="Unmitigated Industry Risk Level (Conceptual Scale 1–10)",
        y=df_impact["Dimension"],
        x=df_impact["Conventional Fast-Fashion E-Commerce Risk"],
        orientation="h",
        marker_color="#14213D",
    )
)
fig_fp.add_trace(
    go.Bar(
        name="Proposed FPINK Strategy Focus (Conceptual Scale 1–10)",
        y=df_impact["Dimension"],
        x=df_impact["Proposed FPINK Responsibility Priority"],
        orientation="h",
        marker_color="#F2A7C6",
    )
)
fig_fp.update_layout(
    barmode="group",
    height=380,
    margin=dict(l=10, r=20, t=50, b=20),
    title="Conceptual Comparison: E-Commerce Risks vs. Proposed FPINK Safeguard Priorities",
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#F5F7FA",
    xaxis=dict(range=[0, 11], title="Conceptual Design Priority / Risk Intensity (1–10)"),
    yaxis=dict(autorange="reversed"),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    font=dict(family="Inter, sans-serif", color="#263238"),
)
st.plotly_chart(fig_fp, width="stretch")

summary_table = pd.DataFrame(
    [
        {
            "Focus Area": "Accessibility & Digital Inclusion",
            "Expected Positive Impact": "Broader participation for rural, mobility-limited, and assistive-tech users",
            "Potential Challenge": "Ongoing cost of maintaining accessible, multi-format web features",
            "Proposed FPINK Strategy": "WCAG-compliant UI & low-bandwidth image optimisation",
        },
        {
            "Focus Area": "Representation & Culture",
            "Expected Positive Impact": "Stronger consumer trust and visibility for diverse communities",
            "Potential Challenge": "Risk of performative branding if diversity is superficial",
            "Proposed FPINK Strategy": "Partner with diverse Canadian creators and adaptive-fit designers",
        },
        {
            "Focus Area": "Privacy & Data Security",
            "Expected Positive Impact": "Higher consumer confidence and reduced tracking exposure",
            "Potential Challenge": "Less granular ad targeting compared to surveillance-heavy rivals",
            "Proposed FPINK Strategy": "Privacy-by-design, opt-in consent, and zero third-party data resale",
        },
        {
            "Focus Area": "Sustainable Consumption",
            "Expected Positive Impact": "Lower textile waste, fewer returns, longer garment lifespans",
            "Potential Challenge": "Higher per-item prices can limit affordability for low-income buyers",
            "Proposed FPINK Strategy": "Transparent sizing, repair guides, and circular resale credits",
        },
    ]
)
st.dataframe(summary_table, width="stretch", hide_index=True)

st.write("")
st.page_link(
    "pages/4_Blog_Resources.py",
    label="Next: Explore Verified Canadian Reports & Learning Resources →",
    width="stretch",
)

render_footer()
