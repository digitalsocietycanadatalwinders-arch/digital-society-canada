"""
Verified Canadian digital access, social media, and online safety statistics.

Sources:
- Statistics Canada, Canadian Internet Use Survey (CIUS), 2022 (released July 20, 2023).
- Canadian Radio-television and Telecommunications Commission (CRTC) & Innovation,
  Science and Economic Development Canada (ISED), Canada's Connectivity Strategy.
- Office of the Auditor General of Canada (OAG), Report 2: Connectivity in Rural
  and Remote Areas (2023).
"""

# Core headline metrics shown on Home and Digital Media pages
HEADLINE_STATS = [
    {
        "label": "Canadians (15+) Using the Internet",
        "value": "95%",
        "delta": "+3 pts vs. 2020 (92%)",
        "source": "Statistics Canada, CIUS 2022",
    },
    {
        "label": "Households with 50/10 Mbps Access (Canada)",
        "value": "90.9%–96.4%",
        "delta": "CRTC universal target: 50/10 Mbps",
        "source": "CRTC / ISED Connectivity Reporting",
    },
    {
        "label": "First Nations Reserves with 50/10 Mbps",
        "value": "42.9%",
        "delta": "57.1% unserved or underserved",
        "source": "Office of the Auditor General of Canada, 2023",
    },
    {
        "label": "Youth (15–24) Exposed to Suspected False Info",
        "value": "84%",
        "delta": "vs. 70% national average",
        "source": "Statistics Canada, CIUS 2022",
    },
]

# Broadband 50/10 Mbps availability comparison across community types
BROADBAND_COVERAGE_DATA = [
    {
        "Community Group": "Urban Households",
        "Access (%)": 99.3,
        "Unserved (%)": 0.7,
        "Source": "OAG / CRTC Baseline Data (2023)",
    },
    {
        "Community Group": "Canada Overall (2021–2023 range)",
        "Access (%)": 93.5,
        "Unserved (%)": 6.5,
        "Source": "CRTC / ISED Broadband Reporting",
    },
    {
        "Community Group": "Rural & Remote Communities",
        "Access (%)": 62.0,
        "Unserved (%)": 38.0,
        "Source": "OAG Report 2 Baseline / Rural Reporting",
    },
    {
        "Community Group": "First Nations Reserves",
        "Access (%)": 42.9,
        "Unserved (%)": 57.1,
        "Source": "Office of the Auditor General of Canada (2023)",
    },
]

# Internet usage and digital service adoption (Statistics Canada CIUS 2022)
INTERNET_USAGE_DATA = [
    {
        "Indicator": "Overall Internet Use (Age 15+)",
        "Urban / Youth (%)": 95.1,
        "Rural / Overall (%)": 91.9,
        "Category": "Urban vs. Rural Internet Use",
        "Source": "Statistics Canada, CIUS 2022",
    },
    {
        "Indicator": "Digital Government Services Use",
        "Urban / Youth (%)": 77.6,
        "Rural / Overall (%)": 70.2,
        "Category": "Urban vs. Rural Digital Participation",
        "Source": "Statistics Canada, CIUS 2022",
    },
]

# Youth vs. General Population digital media & misinformation metrics (StatCan CIUS 2022 / 2023)
YOUTH_MEDIA_DATA = [
    {
        "Metric": "Use Social Media for News & Information",
        "Youth (15–24)": 62,
        "Older Adults": 18,
        "Source": "Statistics Canada (2023)",
    },
    {
        "Metric": "Saw Suspected False/Misleading Info Online",
        "Youth (15–24)": 84,
        "National Average": 70,
        "Source": "Statistics Canada, CIUS 2022",
    },
    {
        "Metric": "Reported High Concern About Misinformation",
        "Youth (15–24)": 41,
        "National Average": 59,
        "Source": "Statistics Canada, CIUS 2022",
    },
]

# Federal Universal Broadband Targets (ISED / CRTC)
FEDERAL_TARGETS = [
    {"Year": "2020 (Home 50+ Mbps reported)", "Share (%)": 72.0, "Type": "Observed (CIUS)"},
    {"Year": "2022 (Home 50+ Mbps reported)", "Share (%)": 87.0, "Type": "Observed (CIUS)"},
    {"Year": "2026 (Federal Target)", "Share (%)": 98.0, "Type": "Government of Canada Target"},
    {"Year": "2030 (Universal Target)", "Share (%)": 100.0, "Type": "Government of Canada Target"},
]
