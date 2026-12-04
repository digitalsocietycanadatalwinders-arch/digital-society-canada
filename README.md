# Digital Society Canada

**Exploring Digital Inequality, Social Networking, Cultural Transformation and Responsible Digital Innovation.**

An academic multipage web application built with **Python**, **Streamlit**, **Plotly**, **HTML**, and **Custom CSS** for *Lab 2: Website Development*. The site investigates the social impacts of digital media in Canada alongside the conceptual **FPINK** digital fashion business case study.

---

## Project Structure

```text
digital_society_canada/
├── app.py                        # Page 1: Home (Hero, Pillars, Canadian Stats, FPINK Spotlight)
├── requirements.txt              # Python dependencies for local & Streamlit Cloud execution
├── style.css                     # Custom editorial CSS (Poppins/Inter, Navy/Blue/Soft Pink palette)
├── reflection.md                 # 200–250 word academic reflection
├── README.md                     # Documentation & deployment guide
├── .gitignore                    # Git ignore rules
├── .streamlit/
│   └── config.toml               # Streamlit theme & navigation configuration
├── pages/
│   ├── 1_About.py                # Page 2: About, Objectives, Communities & Learning Outcomes
│   ├── 2_Digital_Media.py        # Page 3: Digital Divide, Social Networking, Culture & Future
│   ├── 3_FPINK_Case_Study.py     # Page 4: FPINK Conceptual Case Study & Impact Analysis
│   └── 4_Blog_Resources.py       # Page 5: Curated Resources, Filters & Educational Videos
├── assets/
│   ├── images/                   # Editorial illustrations & diagrams
│   ├── icons/                    # Custom SVG UI icons
│   └── videos/                   # Local overview MP4 video
└── data/
    ├── __init__.py
    ├── resources.py              # Verified curated Canadian & global resources (6 categories)
    ├── statistics.py             # Verified Canadian broadband & digital participation metrics
    └── ui.py                     # Shared navigation bar, CSS loader & footer components
```

---

## Running Locally in Visual Studio Code (VS Code)

1. Open the `digital_society_canada` folder in **VS Code**.
2. Open the integrated terminal (`Ctrl + \``) and create/activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Launch the website:
   ```bash
   streamlit run app.py
   ```
   *(If `streamlit` is not on your system PATH on Windows, run `python -m streamlit run app.py`.)*
5. Open the local URL shown in the terminal (typically `http://localhost:8501`) in your browser.

---

## Deploying to Streamlit Community Cloud via GitHub

1. **Create a GitHub Repository:**
   - Sign in to [GitHub](https://github.com) and create a new public repository (e.g., `digital-society-canada`).
2. **Upload the Complete Project:**
   - Initialize Git inside `digital_society_canada/` and push all files (`app.py`, `pages/`, `assets/`, `data/`, `style.css`, `requirements.txt`, `.streamlit/config.toml`, `README.md`, `reflection.md`):
     ```bash
     git init
     git add .
     git commit -m "Initial commit: Digital Society Canada website"
     git branch -M main
     git remote add origin https://github.com/<your-username>/digital-society-canada.git
     git push -u origin main
     ```
3. **Connect GitHub to Streamlit Community Cloud:**
   - Visit [share.streamlit.io](https://share.streamlit.io) and sign in with your GitHub account.
   - Click **New app** and select your repository and branch (`main`).
4. **Configure Main Application File:**
   - Set **Main file path** to `app.py`.
5. **Deploy & Obtain Public URL:**
   - Click **Deploy!** Streamlit Community Cloud installs packages from `requirements.txt`, starts the app, and generates a public `*.streamlit.app` URL.
6. **Verify Deployed Website:**
   - Test all five pages, interactive charts, resource filters, images, video playback, and external links on both desktop and mobile viewports.

---

## Primary Academic & Government Sources

- **Statistics Canada** — *Canadian Internet Use Survey (CIUS), 2022*
- **Innovation, Science and Economic Development Canada (ISED)** — *Canada's Connectivity Strategy*, *Universal Broadband Fund*, *Connecting Families*, *AIDA Companion Document*
- **Office of the Auditor General of Canada (2023)** — *Connectivity in Rural and Remote Areas*
- **Canadian Radio-television and Telecommunications Commission (CRTC)** — *Broadband 50/10 Mbps Benchmark & Broadband Fund*
- **MediaSmarts**, **The Dais**, **Office of the Privacy Commissioner of Canada (OPC)**, and **Ellen MacArthur Foundation**
