"""
Shared UI components, CSS loader, navigation header, and footer for Digital Society Canada.
"""

from pathlib import Path
import base64
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGES_DIR = BASE_DIR / "assets" / "images"
ICONS_DIR = BASE_DIR / "assets" / "icons"
VIDEOS_DIR = BASE_DIR / "assets" / "videos"


def init_page(page_title: str, page_icon: str = "🇨🇦") -> None:
    """Configure page settings, load external stylesheet, and render top navigation."""
    st.set_page_config(
        page_title=page_title,
        page_icon=page_icon,
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    load_css()
    render_navbar()


def load_css() -> None:
    """Inject custom CSS from style.css."""
    css_path = BASE_DIR / "style.css"
    if css_path.exists():
        css_text = css_path.read_text(encoding="utf-8")
        st.markdown(f"<style>{css_text}</style>", unsafe_allow_html=True)


def get_icon_html(filename: str, size: int = 26) -> str:
    """Read an SVG icon from assets/icons and return an inline-ready HTML string."""
    icon_path = ICONS_DIR / filename
    if not icon_path.exists():
        return ""
    svg = icon_path.read_text(encoding="utf-8").strip()
    svg = svg.replace('width="36"', f'width="{size}"').replace('height="36"', f'height="{size}"')
    return svg


def get_image_base64(filename: str) -> str:
    """Encode a local image from assets/images as a base64 data URI for custom HTML banners."""
    img_path = IMAGES_DIR / filename
    if not img_path.exists():
        return ""
    encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
    ext = img_path.suffix.lstrip(".").lower() or "png"
    return f"data:image/{ext};base64,{encoded}"


def render_navbar() -> None:
    """Render consistent editorial brand bar and five-page navigation across all pages."""
    st.markdown(
        """
        <div class="top-brand-bar">
            <div class="brand-left">
                <div class="brand-mark">DSC</div>
                <div>
                    <p class="brand-title">Digital Society Canada</p>
                    <p class="brand-tagline">Digital Inequality, Social Media, Culture &amp; Responsible Innovation</p>
                </div>
            </div>
            <span class="brand-badge">Lab 2 · Academic Research &amp; FPINK Case Study</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    nav_cols = st.columns(5, gap="small")
    with nav_cols[0]:
        st.page_link("app.py", label="Home", width="stretch")
    with nav_cols[1]:
        st.page_link("pages/1_About.py", label="About", width="stretch")
    with nav_cols[2]:
        st.page_link("pages/2_Digital_Media.py", label="Digital Media", width="stretch")
    with nav_cols[3]:
        st.page_link("pages/3_FPINK_Case_Study.py", label="FPINK Case Study", width="stretch")
    with nav_cols[4]:
        st.page_link("pages/4_Blog_Resources.py", label="Blog & Resources", width="stretch")


def render_section_header(kicker: str, title: str, lead: str = "", pink: bool = False) -> None:
    """Render a consistent editorial section heading with kicker and optional lead paragraph."""
    kicker_cls = "section-kicker pink" if pink else "section-kicker"
    lead_html = f'<p class="section-lead">{lead}</p>' if lead else ""
    st.markdown(
        f"""
        <div class="section-header">
            <div class="{kicker_cls}">{kicker}</div>
            <h2 class="section-title">{title}</h2>
            {lead_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """Render a consistent professional footer across all five pages."""
    with st.container(key="site-footer"):
        st.markdown(
            """
            <footer class="site-footer">
                <div class="footer-brand-grid">
                    <div>
                        <h3>Digital Society Canada</h3>
                        <p class="footer-tagline">
                            Exploring Digital Inequality, Social Networking and Cultural Transformation.
                        </p>
                    </div>
                    <div class="footer-creator">
                        <h4>Creator</h4>
                        <p><strong>Talwinder Singh Tiwana</strong></p>
                        <p>Student ID: NF3001214</p>
                        <p>Programme: MA Digital Media and Global Communication</p>
                    </div>
                </div>
                <div class="footer-navigation">
                    <h4>Quick Navigation</h4>
                </div>
            </footer>
            """,
            unsafe_allow_html=True,
        )

        nav_cols = st.columns(5, gap="small")
        page_links = (
            ("app.py", "Home"),
            ("pages/1_About.py", "About"),
            ("pages/2_Digital_Media.py", "Digital Media"),
            ("pages/3_FPINK_Case_Study.py", "FPINK Case Study"),
            ("pages/4_Blog_Resources.py", "Blog & Resources"),
        )
        for column, (page, label) in zip(nav_cols, page_links):
            with column:
                st.page_link(page, label=label, width="stretch")

        st.markdown(
            """
            <div class="footer-bottom">
                <span>© 2026 Digital Society Canada. All rights reserved.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
