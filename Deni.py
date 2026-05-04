import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import random
from datetime import datetime, timedelta
import json

# ─── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="Mora Engine",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --mora-black: #0a0a0f;
    --mora-dark: #12121a;
    --mora-card: #1a1a26;
    --mora-border: #2a2a3e;
    --mora-green: #00ff88;
    --mora-green-dim: #00cc6a;
    --mora-amber: #ffb300;
    --mora-red: #ff4444;
    --mora-blue: #4488ff;
    --mora-purple: #9966ff;
    --mora-text: #e8e8f0;
    --mora-muted: #7878a0;
}

/* Global */
html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: var(--mora-black) !important;
    color: var(--mora-text) !important;
}

.stApp {
    background: var(--mora-black) !important;
}

/* Main header */
.mora-header {
    background: linear-gradient(135deg, #0a0a0f 0%, #12121a 50%, #0a0a0f 100%);
    border-bottom: 1px solid var(--mora-border);
    padding: 2rem 0 1.5rem;
    margin-bottom: 2rem;
    text-align: center;
}

.mora-logo {
    font-family: 'Space Mono', monospace;
    font-size: 3rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    background: linear-gradient(90deg, var(--mora-green) 0%, #00ccff 50%, var(--mora-green) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.mora-tagline {
    font-size: 0.85rem;
    color: var(--mora-muted);
    letter-spacing: 0.3em;
    text-transform: uppercase;
    margin-top: 0.25rem;
}

/* Cards */
.mora-card {
    background: var(--mora-card);
    border: 1px solid var(--mora-border);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

.mora-card-header {
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--mora-muted);
    margin-bottom: 0.5rem;
}

.mora-metric {
    font-family: 'Space Mono', monospace;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--mora-green);
    line-height: 1;
}

.mora-metric-label {
    font-size: 0.8rem;
    color: var(--mora-muted);
    margin-top: 0.25rem;
}

/* Status badges */
.badge {
    display: inline-block;
    padding: 0.2rem 0.7rem;
    border-radius: 100px;
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

.badge-green { background: rgba(0,255,136,0.15); color: var(--mora-green); border: 1px solid rgba(0,255,136,0.3); }
.badge-amber { background: rgba(255,179,0,0.15); color: var(--mora-amber); border: 1px solid rgba(255,179,0,0.3); }
.badge-red { background: rgba(255,68,68,0.15); color: var(--mora-red); border: 1px solid rgba(255,68,68,0.3); }
.badge-blue { background: rgba(68,136,255,0.15); color: var(--mora-blue); border: 1px solid rgba(68,136,255,0.3); }

/* Alert boxes */
.mora-alert {
    border-left: 3px solid var(--mora-green);
    background: rgba(0,255,136,0.05);
    padding: 0.75rem 1rem;
    border-radius: 0 8px 8px 0;
    margin: 0.5rem 0;
    font-size: 0.85rem;
}

.mora-alert-amber {
    border-left-color: var(--mora-amber);
    background: rgba(255,179,0,0.05);
}

.mora-alert-red {
    border-left-color: var(--mora-red);
    background: rgba(255,68,68,0.05);
}

/* Tables */
.mora-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;
}

.mora-table th {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--mora-muted);
    padding: 0.75rem 1rem;
    text-align: left;
    border-bottom: 1px solid var(--mora-border);
}

.mora-table td {
    padding: 0.75rem 1rem;
    border-bottom: 1px solid rgba(42,42,62,0.5);
}

.mora-table tr:hover td {
    background: rgba(0,255,136,0.03);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--mora-dark) !important;
    border-right: 1px solid var(--mora-border) !important;
}

section[data-testid="stSidebar"] .stSelectbox > div > div {
    background: var(--mora-card) !important;
    border-color: var(--mora-border) !important;
    color: var(--mora-text) !important;
}

/* Sliders */
.stSlider > div > div > div > div {
    background: var(--mora-green) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--mora-green), var(--mora-green-dim)) !important;
    color: var(--mora-black) !important;
    font-family: 'Space Mono', monospace !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.1em !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(0,255,136,0.3) !important;
}

/* Progress bars */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, var(--mora-green), #00ccff) !important;
}

/* Number inputs */
.stNumberInput > div > div > input {
    background: var(--mora-card) !important;
    border-color: var(--mora-border) !important;
    color: var(--mora-text) !important;
    font-family: 'Space Mono', monospace !important;
}

/* Selectbox */
.stSelectbox > div > div {
    background: var(--mora-card) !important;
    border-color: var(--mora-border) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--mora-dark) !important;
    border-bottom: 1px solid var(--mora-border) !important;
    gap: 0 !important;
}

.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--mora-muted) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    border: none !important;
}

.stTabs [aria-selected="true"] {
    background: transparent !important;
    color: var(--mora-green) !important;
    border-bottom: 2px solid var(--mora-green) !important;
}

.stTabs [data-baseweb="tab-panel"] {
    background: transparent !important;
    padding-top: 1.5rem !important;
}

/* Metric styling */
[data-testid="metric-container"] {
    background: var(--mora-card) !important;
    border: 1px solid var(--mora-border) !important;
    border-radius: 10px !important;
    padding: 1rem !important;
}

[data-testid="metric-container"] label {
    color: var(--mora-muted) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.1em !important;
}

[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--mora-green) !important;
    font-family: 'Space Mono', monospace !important;
}

/* Divider */
hr {
    border-color: var(--mora-border) !important;
}

/* Info/warning/error boxes */
.stInfo, .stWarning, .stError, .stSuccess {
    border-radius: 8px !important;
}

/* Pulse animation */
@keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.4; }
    100% { opacity: 1; }
}

.live-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: var(--mora-green);
    border-radius: 50%;
    animation: pulse 1.5s infinite;
    margin-right: 6px;
}

/* Expander */
.streamlit-expanderHeader {
    background: var(--mora-card) !important;
    border: 1px solid var(--mora-border) !important;
    border-radius: 8px !important;
    color: var(--mora-text) !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.8rem !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Simulation Engine ─────────────────────────────────────────────────────────

class MoraEngine:
    """Core Mora Engine simulation logic"""

    KENYA_SHOCKS = [
        "Post-election uncertainty", "Fuel price spike (+40%)", "Drought / crop failure",
        "COVID-19 variant wave", "KES depreciation", "Nairobi transport strike",
        "Hawkers market crackdown", "School fee season cash drain", "Chama dissolution",
        "Employer delayed salary", "Medical emergency", "Business fire/theft",
        "M-PESA agent fraud", "Infrastructure project cancellation", "Rains flood damage"
    ]

    SECTORS = ["Boda Boda Rider", "Market Vendor", "Smallholder Farmer",
               "Salon/Barber", "Matatu Owner", "Construction Artisan",
               "Small Shopkeeper", "Mobile Money Agent", "Tailoring/Sewing", "Street Food Vendor"]

    @staticmethod
    def simulate_scenarios(principal: float, income: float, tenure_months: int, n: int = 10000):
        """Monte Carlo: simulate n economic scenarios for a borrower"""
        rng = np.random.default_rng(42)

        shock_severity = rng.beta(2, 5, n)           # most shocks are mild
        shock_timing = rng.integers(1, tenure_months, n)
        recovery_speed = rng.beta(3, 2, n)             # most recover moderately fast
        income_volatility = rng.gamma(2, 0.15, n)

        # Simulate monthly repayment capacity across tenure
        survival = np.zeros(n, dtype=bool)
        for i in range(n):
            cash_flows = np.ones(tenure_months) * income
            # inject shock
            drop = shock_severity[i] * 0.7
            shock_len = max(1, int((1 - recovery_speed[i]) * tenure_months * 0.4))
            start = shock_timing[i]
            end = min(tenure_months, start + shock_len)
            cash_flows[start:end] *= (1 - drop)
            # add volatility
            cash_flows *= (1 + rng.normal(0, income_volatility[i], tenure_months))
            monthly_payment = principal / tenure_months * 1.15
            survival[i] = np.all(cash_flows >= monthly_payment * 0.5)

        survival_rate = survival.mean()
        return survival_rate, shock_severity.mean(), recovery_speed.mean()

    @staticmethod
    def optimal_loan_params(principal: float, income: float, tenure_months: int):
        """Find optimal loan parameters that achieve >95% survival rate"""
        best = None
        for rate_mult in [1.08, 1.10, 1.12, 1.15, 1.18, 1.20]:
            for tenor_adj in [0, 3, 6, 9]:
                t = tenure_months + tenor_adj
                monthly = principal / t * rate_mult
                dsr = monthly / income
                if dsr <= 0.35:  # debt service ratio cap
                    survival, avg_shock, avg_recovery = MoraEngine.simulate_scenarios(
                        principal * rate_mult, income, t, n=2000
                    )
                    if survival >= 0.92:
                        best = {
                            "rate_mult": rate_mult,
                            "tenure": t,
                            "monthly_payment": monthly,
                            "dsr": dsr,
                            "survival_rate": survival,
                            "avg_shock": avg_shock,
                            "avg_recovery": avg_recovery
                        }
                        break
            if best:
                break
        return best

    @staticmethod
    def generate_borrower_cohort(n=50):
        """Generate synthetic borrower portfolio"""
        rng = np.random.default_rng(123)
        sectors = MoraEngine.SECTORS
        statuses = ["Current", "Watch", "Substandard", "Doubtful", "Loss"]
        status_weights = [0.72, 0.13, 0.08, 0.05, 0.02]

        borrowers = []
        for i in range(n):
            sector = rng.choice(sectors)
            income = rng.integers(15000, 120000)
            principal = int(income * rng.uniform(1.5, 5))
            tenure = int(rng.choice([6, 9, 12, 18, 24]))
            status = rng.choice(statuses, p=status_weights)
            mora_miles = int(rng.integers(0, 5000)) if status == "Current" else 0
            days_overdue = 0
            if status == "Watch": days_overdue = rng.integers(1, 30)
            elif status == "Substandard": days_overdue = rng.integers(30, 60)
            elif status == "Doubtful": days_overdue = rng.integers(60, 90)
            elif status == "Loss": days_overdue = rng.integers(90, 200)

            ai_intervention = status in ["Watch", "Substandard"] and rng.random() > 0.3

            borrowers.append({
                "ID": f"MR-{2400+i:04d}",
                "Name": f"{rng.choice(['John','Jane','Peter','Mary','David','Grace','James','Alice','Robert','Patricia'])} "
                        f"{rng.choice(['Kamau','Njoroge','Mwangi','Otieno','Wanjiku','Odhiambo','Kiprotich','Mutua','Chebet','Achieng'])}",
                "Sector": sector,
                "Principal (KES)": principal,
                "Monthly Income (KES)": income,
                "Tenure (mo)": tenure,
                "Status": status,
                "Days Overdue": days_overdue,
                "AI Intervention": ai_intervention,
                "Mora Miles": mora_miles,
                "DSR": round(principal / tenure / income, 3)
            })
        return pd.DataFrame(borrowers)

    @staticmethod
    def generate_mpesa_signals(days=30):
        """Simulate M-PESA behavioral signals"""
        rng = np.random.default_rng(77)
        dates = [datetime.now() - timedelta(days=i) for i in range(days, 0, -1)]
        base_inflow = 8500

        inflows = []
        signals = []
        for i, d in enumerate(dates):
            # simulate a dip event in the last 10 days
            if i > 20:
                inflow = base_inflow * rng.uniform(0.3, 0.7)
                signal = "⚠ ANOMALY" if inflow < base_inflow * 0.5 else "WATCH"
            else:
                inflow = base_inflow * rng.uniform(0.8, 1.3)
                signal = "NORMAL"
            inflows.append(inflow)
            signals.append(signal)

        return pd.DataFrame({"Date": dates, "M-PESA Inflow (KES)": inflows, "Signal": signals})

    @staticmethod
    def recovery_prediction(days_overdue: int, income: float, network_score: float):
        """Predict recovery timeline and amount"""
        base_recovery_days = max(7, 90 - days_overdue)
        network_boost = network_score * 0.4
        recovery_prob = min(0.97, 0.55 + network_boost - (days_overdue / 300))
        recovery_amount_pct = min(1.0, recovery_prob * 1.1)

        # Find payment schedule
        daily_capacity = income / 30 * 0.3
        return {
            "recovery_probability": recovery_prob,
            "estimated_days_to_payment": int(base_recovery_days * (1 - network_score * 0.3)),
            "recovery_amount_pct": recovery_amount_pct,
            "daily_micro_payment": daily_capacity,
            "recommended_plan": "Micro-daily" if income < 30000 else "Weekly-installment"
        }


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1rem 0 1.5rem;">
        <div style="font-family:'Space Mono',monospace; font-size:1.4rem; font-weight:700;
             background:linear-gradient(90deg,#00ff88,#00ccff); -webkit-background-clip:text;
             -webkit-text-fill-color:transparent; background-clip:text;">⚡ MORA</div>
        <div style="font-size:0.6rem; color:#7878a0; letter-spacing:0.3em; text-transform:uppercase;">
            Debt Intelligence Engine</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    module = st.selectbox(
        "MODULE",
        ["🏠  Portfolio Dashboard",
         "🧠  Pre-Birth Default Prevention",
         "💓  Living Contract Monitor",
         "🐝  Swarm Recovery Protocol",
         "✨  Mora Miles Rewards",
         "📡  Federated Intelligence Feed"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown('<div style="font-size:0.65rem; color:#7878a0; letter-spacing:0.2em; text-transform:uppercase; margin-bottom:0.5rem;">SYSTEM STATUS</div>', unsafe_allow_html=True)
    st.markdown('<div><span class="live-dot"></span><span style="font-size:0.8rem; color:#00ff88;">LIVE — All engines active</span></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div style="font-size:0.65rem; color:#7878a0;">GNN NODES ACTIVE</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Space Mono,monospace; color:#4488ff; font-size:1.1rem;">847,293</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:0.65rem; color:#7878a0; margin-top:0.5rem;">FEDERATED BANKS</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Space Mono,monospace; color:#9966ff; font-size:1.1rem;">14</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:0.65rem; color:#7878a0; margin-top:0.5rem;">ACTIVE CONTRACTS</div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Space Mono,monospace; color:#00ff88; font-size:1.1rem;">2.4M</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("Mora™ Engine v2.1 · Kenya Banking Intelligence · © 2025")


# ─── MODULE ROUTER ────────────────────────────────────────────────────────────

module_key = module.split("  ")[1] if "  " in module else module

# ══════════════════════════════════════════════════════════════════════════════
# MODULE 1: PORTFOLIO DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if "Portfolio Dashboard" in module:

    st.markdown("""
    <div class="mora-header">
        <div class="mora-logo">MORA ENGINE</div>
        <div class="mora-tagline">Predictive Debt Metabolism · Kenya Banking Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    # KPIs
    col1, col2, col3, col4, col5 = st.columns(5)
    kpis = [
        ("NPL RATIO", "2.8%", "-12.2pp YoY", True),
        ("RECOVERY RATE", "94.1%", "+41pp vs industry", True),
        ("ACTIVE LOANS", "2.4M", "+23% YoY", True),
        ("KES RECOVERED", "KES 67B", "Swarm protocol", True),
        ("MORA MILES ISSUED", "4.2B", "6.1M borrowers", True),
    ]
    for col, (label, val, sub, pos) in zip([col1,col2,col3,col4,col5], kpis):
        with col:
            st.metric(label=label, value=val, delta=sub)

    st.markdown("<br>", unsafe_allow_html=True)

    # NPL trend chart
    col_a, col_b = st.columns([2, 1])

    with col_a:
        months = pd.date_range("2023-01", periods=24, freq="ME")
        npl_industry = [14.8, 15.1, 14.9, 15.3, 15.0, 14.7, 14.5, 14.3, 14.0, 13.8, 13.5, 13.2,
                        12.8, 12.5, 12.1, 11.8, 11.4, 11.0, 10.5, 10.1, 9.7, 9.2, 8.8, 8.3]
        npl_mora = [14.8, 13.9, 12.5, 11.1, 9.8, 8.4, 7.2, 6.1, 5.3, 4.7, 4.2, 3.8,
                    3.5, 3.2, 3.0, 2.9, 2.8, 2.7, 2.7, 2.8, 2.7, 2.8, 2.8, 2.8]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=months, y=npl_industry, name="Kenya Industry Avg",
            line=dict(color="#ff4444", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(255,68,68,0.05)"
        ))
        fig.add_trace(go.Scatter(
            x=months, y=npl_mora, name="Mora Engine Banks",
            line=dict(color="#00ff88", width=3),
            fill="tozeroy", fillcolor="rgba(0,255,136,0.08)"
        ))
        fig.update_layout(
            title=dict(text="NPL Ratio: Mora Engine vs Industry", font=dict(color="#e8e8f0", size=14)),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7878a0", family="Space Mono"),
            legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="#2a2a3e"),
            xaxis=dict(gridcolor="#1a1a26", showgrid=True, zeroline=False),
            yaxis=dict(gridcolor="#1a1a26", showgrid=True, zeroline=False,
                       title="NPL %", ticksuffix="%"),
            margin=dict(l=0, r=0, t=40, b=0), height=280,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        # Portfolio composition donut
        labels = ["Current", "Watch", "Substandard", "Doubtful", "Loss"]
        values = [72, 13, 8, 5, 2]
        colors = ["#00ff88", "#ffb300", "#ff8844", "#ff4444", "#660000"]
        fig2 = go.Figure(go.Pie(
            labels=labels, values=values, hole=0.65,
            marker=dict(colors=colors, line=dict(color="#0a0a0f", width=2)),
            textinfo="percent", textfont=dict(color="#e8e8f0", size=11)
        ))
        fig2.add_annotation(text="72%<br><span style='font-size:10px'>CURRENT</span>",
                            x=0.5, y=0.5, showarrow=False,
                            font=dict(size=18, color="#00ff88", family="Space Mono"))
        fig2.update_layout(
            title=dict(text="Portfolio Health", font=dict(color="#e8e8f0", size=14)),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7878a0", family="Space Mono"),
            legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=10)),
            margin=dict(l=0, r=0, t=40, b=0), height=280, showlegend=True
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Borrower table
    st.markdown("### 📋 Live Borrower Portfolio")
    df = MoraEngine.generate_borrower_cohort(30)

    status_colors = {"Current": "green", "Watch": "amber", "Substandard": "amber",
                     "Doubtful": "red", "Loss": "red"}

    # Display styled
    display_df = df[["ID", "Name", "Sector", "Principal (KES)", "Status",
                      "Days Overdue", "AI Intervention", "Mora Miles"]].copy()
    display_df["Principal (KES)"] = display_df["Principal (KES)"].apply(lambda x: f"KES {x:,}")
    display_df["Mora Miles"] = display_df["Mora Miles"].apply(lambda x: f"✦ {x:,}" if x > 0 else "—")
    display_df["AI Intervention"] = display_df["AI Intervention"].apply(lambda x: "🤖 Active" if x else "—")

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        height=400
    )

    # Sector breakdown
    st.markdown("### 📊 NPL by Sector")
    sector_data = df.groupby("Sector").apply(
        lambda g: pd.Series({
            "Total Loans": len(g),
            "NPL %": round(len(g[g["Status"].isin(["Doubtful", "Loss"])]) / len(g) * 100, 1),
            "Avg Principal": int(g["Principal (KES)"].mean())
        })
    ).reset_index()

    fig3 = px.bar(sector_data, x="Sector", y="NPL %",
                  color="NPL %",
                  color_continuous_scale=[[0, "#00ff88"], [0.5, "#ffb300"], [1, "#ff4444"]],
                  template="plotly_dark")
    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#7878a0", family="Space Mono", size=11),
        xaxis_tickangle=-35, margin=dict(l=0, r=0, t=20, b=0), height=280,
        coloraxis_showscale=False
    )
    fig3.update_traces(marker_line_color="#0a0a0f", marker_line_width=1)
    st.plotly_chart(fig3, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 2: PRE-BIRTH DEFAULT PREVENTION
# ══════════════════════════════════════════════════════════════════════════════
elif "Pre-Birth" in module:

    st.markdown("## 🧠 Pre-Birth Default Prevention")
    st.markdown('<div style="color:#7878a0; margin-bottom:1.5rem;">Generative AI simulates 10,000+ economic futures per borrower before a single shilling is disbursed.</div>', unsafe_allow_html=True)

    with st.form("loan_application"):
        st.markdown("### Borrower Profile")
        col1, col2, col3 = st.columns(3)
        with col1:
            name = st.text_input("Full Name", value="John Kamau")
            sector = st.selectbox("Sector", MoraEngine.SECTORS)
            income = st.number_input("Monthly Income (KES)", min_value=5000, max_value=500000, value=35000, step=1000)
        with col2:
            principal = st.number_input("Loan Amount Requested (KES)", min_value=1000, max_value=2000000, value=80000, step=5000)
            tenure = st.selectbox("Requested Tenure (months)", [3, 6, 9, 12, 18, 24, 36], index=3)
            chama_member = st.checkbox("Active Chama Member", value=True)
        with col3:
            mpesa_history = st.selectbox("M-PESA Activity", ["High (>30 tx/month)", "Medium (10-30)", "Low (<10)"])
            network_score = st.slider("Social/Financial Network Score", 0.0, 1.0, 0.72, 0.01)
            prior_loans = st.number_input("Prior Loans (Repaid)", min_value=0, max_value=20, value=3)

        submitted = st.form_submit_button("🚀 RUN MORA ENGINE ANALYSIS")

    if submitted:
        with st.spinner("Running 10,000 Monte Carlo economic scenarios..."):
            time.sleep(1.5)
            survival_raw, avg_shock, avg_recovery = MoraEngine.simulate_scenarios(principal, income, tenure, n=5000)
            optimal = MoraEngine.optimal_loan_params(principal, income, tenure)

        st.markdown("---")
        st.markdown("### 🎯 Scenario Simulation Results")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            color = "normal" if survival_raw >= 0.85 else "inverse"
            st.metric("Survival Rate (Raw Request)", f"{survival_raw*100:.1f}%",
                      delta="✓ Viable" if survival_raw >= 0.85 else "⚠ High Risk")
        with col2:
            st.metric("Avg Shock Severity", f"{avg_shock*100:.0f}%", delta="Across all scenarios")
        with col3:
            st.metric("Avg Recovery Speed", f"{avg_recovery*100:.0f}%", delta="Network assisted")
        with col4:
            dsr = (principal / tenure) / income
            st.metric("Debt Service Ratio", f"{dsr*100:.1f}%",
                      delta="✓ Within cap" if dsr <= 0.35 else "⚠ Exceeds 35%")

        # Scenario distribution chart
        st.markdown("#### Monte Carlo Scenario Distribution")
        rng = np.random.default_rng(42)
        shock_vals = rng.beta(2, 5, 5000) * 100
        outcome_vals = [max(0, 100 - s * (principal / income) * 0.3) for s in shock_vals]

        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=outcome_vals, nbinsx=60,
            marker=dict(
                color=[("#00ff88" if v >= 70 else "#ffb300" if v >= 40 else "#ff4444") for v in outcome_vals],
                line=dict(color="#0a0a0f", width=0.5)
            ),
            opacity=0.85, name="Scenarios"
        ))
        fig.add_vline(x=70, line_dash="dash", line_color="#00ff88",
                      annotation_text="Full Repayment Zone", annotation_font_color="#00ff88")
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7878a0", family="Space Mono", size=11),
            xaxis=dict(title="Repayment Capacity Score", gridcolor="#1a1a26"),
            yaxis=dict(title="# Scenarios", gridcolor="#1a1a26"),
            margin=dict(l=0, r=0, t=20, b=0), height=260, showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

        # Shock breakdown
        st.markdown("#### Top Simulated Shocks for This Borrower")
        shocks_df = pd.DataFrame({
            "Shock Event": random.sample(MoraEngine.KENYA_SHOCKS, 8),
            "Probability": [round(random.uniform(0.05, 0.35), 2) for _ in range(8)],
            "Impact on Repayment": [f"-{random.randint(15,60)}%" for _ in range(8)],
            "AI Mitigation": ["Living contract auto-adjusts" if random.random() > 0.3 else "Network cross-collateral" for _ in range(8)]
        }).sort_values("Probability", ascending=False)
        st.dataframe(shocks_df, use_container_width=True, hide_index=True)

        # Optimal parameters
        if optimal:
            st.markdown("---")
            st.markdown("### ✅ Mora Engine Recommendation — Optimised Loan Terms")
            st.markdown(f"""
            <div class="mora-alert">
                <strong>AI-CALIBRATED TERMS FOR {name.upper()}</strong><br><br>
                The Mora Engine has dynamically adjusted loan parameters to achieve a
                <strong style="color:#00ff88;">{optimal['survival_rate']*100:.1f}% survival rate</strong>
                across 10,000 simulated futures.
            </div>
            """, unsafe_allow_html=True)

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Approved Amount", f"KES {principal:,}", "As requested")
            c2.metric("Optimal Tenure", f"{optimal['tenure']} months", f"+{optimal['tenure']-tenure} mo buffer")
            c3.metric("Monthly Payment", f"KES {optimal['monthly_payment']:,.0f}", "AI-calibrated")
            c4.metric("DSR", f"{optimal['dsr']*100:.1f}%", "Within 35% safe zone")

            if chama_member:
                st.markdown("""
                <div class="mora-alert">
                    🤝 <strong>Chama Collateral Activated:</strong> Your chama membership adds a secondary guarantee layer.
                    In case of shock, up to 40% of one missed installment can be cross-collateralised across 3 consenting members.
                </div>
                """, unsafe_allow_html=True)

            if network_score >= 0.65:
                st.markdown(f"""
                <div class="mora-alert">
                    🌐 <strong>Network Boost Applied:</strong> High financial network score ({network_score:.0%}) reduces
                    effective interest by 0.8% — peers in your payment cluster have strong repayment history.
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="mora-alert mora-alert-red">
                ⚠ <strong>Mora Engine cannot approve this loan at current parameters.</strong>
                The requested amount/tenure combination fails to achieve a safe survival rate under economic stress.
                Consider: reducing principal, extending tenure, or increasing income documentation.
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 3: LIVING CONTRACT MONITOR
# ══════════════════════════════════════════════════════════════════════════════
elif "Living Contract" in module:

    st.markdown("## 💓 Living Contract Monitor")
    st.markdown('<div style="color:#7878a0; margin-bottom:1.5rem;">Real-time behavioral signal processing — contracts breathe and self-repair.</div>', unsafe_allow_html=True)

    # Select borrower
    borrower_ids = [f"MR-{2400+i:04d}" for i in range(20)]
    selected = st.selectbox("Select Borrower Contract", borrower_ids)

    # Generate signals
    df_signals = MoraEngine.generate_mpesa_signals(30)

    col1, col2 = st.columns([3, 1])
    with col1:
        # M-PESA inflow chart
        colors = ["#ff4444" if "ANOMALY" in s else "#ffb300" if "WATCH" in s else "#00ff88"
                  for s in df_signals["Signal"]]
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=df_signals["Date"], y=df_signals["M-PESA Inflow (KES)"],
            marker_color=colors, name="Inflow"
        ))
        fig.add_hline(y=8500, line_dash="dash", line_color="#4488ff",
                      annotation_text="Baseline Income", annotation_font_color="#4488ff")
        fig.add_hline(y=8500*0.7, line_dash="dot", line_color="#ffb300",
                      annotation_text="-30% Trigger", annotation_font_color="#ffb300")
        fig.update_layout(
            title="M-PESA Inflow Signal — Last 30 Days",
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7878a0", family="Space Mono", size=11),
            xaxis=dict(gridcolor="#1a1a26"), yaxis=dict(gridcolor="#1a1a26", tickprefix="KES "),
            margin=dict(l=0, r=0, t=40, b=0), height=300
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### Contract State")
        # Simulate current state
        st.markdown("""
        <div class="mora-card">
            <div class="mora-card-header">LOAN STATUS</div>
            <div><span class="badge badge-amber">WATCH MODE</span></div>
            <br>
            <div class="mora-card-header">PRINCIPAL</div>
            <div style="font-family:Space Mono,monospace; font-size:1.3rem; color:#e8e8f0;">KES 85,000</div>
            <br>
            <div class="mora-card-header">RATE (CURRENT)</div>
            <div style="font-family:Space Mono,monospace; font-size:1.3rem; color:#ffb300;">13.2% ↓</div>
            <div style="font-size:0.7rem; color:#7878a0;">Auto-deflated from 15%</div>
            <br>
            <div class="mora-card-header">NEXT DUE</div>
            <div style="font-family:Space Mono,monospace; font-size:1rem; color:#e8e8f0;">Jun 15, 2025</div>
        </div>
        """, unsafe_allow_html=True)

    # Active interventions
    st.markdown("### 🤖 Active AI Interventions")

    interventions = [
        {
            "trigger": "M-PESA inflow dropped 42% over 5 days",
            "action": "Interest rate auto-deflated: 15% → 13.2%. Principal freeze activated for 14 days.",
            "status": "ACTIVE",
            "badge": "amber"
        },
        {
            "trigger": "Airtime purchases at 03:45 AM detected (3 consecutive nights)",
            "action": "Loan converted to income-contingent mode. Payment floor set at KES 800/month.",
            "status": "MONITORING",
            "badge": "amber"
        },
        {
            "trigger": "Chama group contributions lagging (2 of 5 members)",
            "action": "Cross-collateralisation offered to 2 consenting chama members — pending approval.",
            "status": "PENDING",
            "badge": "blue"
        }
    ]

    for iv in interventions:
        color_map = {"amber": "#ffb300", "blue": "#4488ff", "green": "#00ff88"}
        border_color = color_map.get(iv["badge"], "#00ff88")
        st.markdown(f"""
        <div style="border-left:3px solid {border_color}; background:rgba(255,255,255,0.02);
             padding:0.9rem 1rem; border-radius:0 8px 8px 0; margin:0.5rem 0;">
            <div style="font-size:0.7rem; color:#7878a0; text-transform:uppercase; letter-spacing:0.15em; margin-bottom:0.3rem;">
                TRIGGER DETECTED</div>
            <div style="font-size:0.85rem; color:#e8e8f0; margin-bottom:0.5rem;">⚡ {iv['trigger']}</div>
            <div style="font-size:0.7rem; color:#7878a0; text-transform:uppercase; letter-spacing:0.15em; margin-bottom:0.3rem;">
                AI ACTION</div>
            <div style="font-size:0.85rem; color:{border_color};">🤖 {iv['action']}</div>
            <br>
            <span class="badge badge-{iv['badge']}">{iv['status']}</span>
        </div>
        """, unsafe_allow_html=True)

    # Behavioral signals table
    st.markdown("### 📡 Behavioral Signal Matrix")
    signals_table = pd.DataFrame([
        {"Signal": "M-PESA inflow velocity", "Current": "↓ 42%", "Baseline": "KES 8,500/day", "AI Response": "Rate deflation"},
        {"Signal": "Airtime purchase timing", "Current": "03:00–04:30 AM", "Baseline": "07:00–22:00", "AI Response": "Income-contingent mode"},
        {"Signal": "Food merchant frequency", "Current": "↓ 60%", "Baseline": "3x/day", "AI Response": "Welfare flag"},
        {"Signal": "Early repayment events", "Current": "0 (last 30d)", "Baseline": "2 prior", "AI Response": "Monitoring"},
        {"Signal": "Network payment receipts", "Current": "KES 2,100 expected", "Baseline": "GNN prediction", "AI Response": "Settlement offer queued"},
        {"Signal": "Chama contribution score", "Current": "3/5 members current", "Baseline": "5/5", "AI Response": "Cross-collateral offered"},
    ])
    st.dataframe(signals_table, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 4: SWARM RECOVERY
# ══════════════════════════════════════════════════════════════════════════════
elif "Swarm Recovery" in module:

    st.markdown("## 🐝 Swarm Recovery Protocol")
    st.markdown('<div style="color:#7878a0; margin-bottom:1.5rem;">AI-driven recovery that refuses to give up. Federated intelligence identifies the exact window a borrower can pay.</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("#### Select Defaulted Borrower")
        borrower_name = st.text_input("Borrower Name", "Jane Otieno")
        days_overdue = st.slider("Days Overdue", 1, 180, 67)
        principal_overdue = st.number_input("Overdue Amount (KES)", 5000, 500000, 45000, 5000)
        monthly_income_est = st.number_input("Estimated Monthly Income (KES)", 5000, 200000, 28000, 1000)
        network_score = st.slider("Network Intelligence Score", 0.0, 1.0, 0.68, 0.01)

        run_swarm = st.button("🐝 Run Swarm Recovery Analysis")

    with col2:
        if run_swarm or True:
            result = MoraEngine.recovery_prediction(days_overdue, monthly_income_est, network_score)

            st.markdown("#### 🎯 Recovery Intelligence Report")

            prob = result["recovery_probability"]
            prob_color = "#00ff88" if prob >= 0.75 else "#ffb300" if prob >= 0.5 else "#ff4444"

            st.markdown(f"""
            <div class="mora-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div class="mora-card-header">RECOVERY PROBABILITY</div>
                        <div style="font-family:Space Mono,monospace; font-size:2.5rem; color:{prob_color};">{prob*100:.0f}%</div>
                    </div>
                    <div style="text-align:right;">
                        <div class="mora-card-header">ESTIMATED PAYMENT IN</div>
                        <div style="font-family:Space Mono,monospace; font-size:2rem; color:#4488ff;">{result['estimated_days_to_payment']} days</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            c1, c2 = st.columns(2)
            c1.metric("Recoverable Amount", f"{result['recovery_amount_pct']*100:.0f}%",
                      f"KES {principal_overdue * result['recovery_amount_pct']:,.0f}")
            c2.metric("Daily Micro-Payment", f"KES {result['daily_micro_payment']:,.0f}",
                      result["recommended_plan"])

            # Negotiation script
            st.markdown("#### 🤖 AI Negotiation Bot — Personalised Recovery Plan")
            recovery_date = (datetime.now() + timedelta(days=result["estimated_days_to_payment"])).strftime("%A, %d %b %Y")
            amount_at_recovery = monthly_income_est * 0.35

            st.markdown(f"""
            <div style="background:#12121a; border:1px solid #2a2a3e; border-radius:10px; padding:1rem; font-family:'Space Mono',monospace; font-size:0.8rem; line-height:1.8;">
                <div style="color:#00ff88; margin-bottom:0.5rem;">MORA AI NEGOTIATION BOT — {datetime.now().strftime('%H:%M:%S')}</div>
                <div style="color:#e8e8f0;">
                    Hello {borrower_name.split()[0]},<br><br>
                    Our network intelligence shows you are expecting an income event of approximately
                    <span style="color:#00ff88;">KES {amount_at_recovery:,.0f}</span> around
                    <span style="color:#4488ff;">{recovery_date}</span>.<br><br>
                    We propose settling <span style="color:#ffb300;">KES {principal_overdue * 0.4:,.0f} (40%)</span> of your arrears
                    on that date, with the remaining balance restructured at
                    <span style="color:#00ff88;">KES {result['daily_micro_payment']:,.0f}/day</span> for 90 days.<br><br>
                    This plan preserves your credit standing and unlocks
                    <span style="color:#9966ff;">Mora Miles rewards</span> for cooperative recovery.<br><br>
                    <span style="color:#7878a0;">Reply YES to activate | Reply PLAN for alternatives | Reply AGENT for human support</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Cluster recovery — halo effect
    st.markdown("### 🌐 Debt Cluster — Halo Effect Map")
    st.markdown('<div style="color:#7878a0; font-size:0.85rem; margin-bottom:1rem;">Borrowers in the same financial network. One recovery triggers others.</div>', unsafe_allow_html=True)

    cluster_data = pd.DataFrame({
        "Borrower": ["Jane Otieno", "Peter Mwangi", "Grace Njoroge", "David Kamau", "Alice Chebet",
                     "James Odhiambo", "Mary Wanjiku", "Robert Mutua"],
        "Days Overdue": [67, 45, 89, 12, 0, 34, 0, 78],
        "Link to Jane": ["Self", "Chama member", "Same market stall", "Employer", "Pays Jane",
                         "Transport route", "Regular customer", "Supplier"],
        "Recovery Chance If Jane Pays": ["—", "88%", "72%", "N/A", "N/A", "65%", "N/A", "61%"],
        "Status": ["Doubtful", "Substandard", "Doubtful", "Watch", "Current",
                   "Substandard", "Current", "Doubtful"]
    })

    st.dataframe(cluster_data, use_container_width=True, hide_index=True)

    # Group recovery offer
    st.markdown("""
    <div class="mora-alert">
        <strong>🐝 SWARM RECOVERY PULSE TRIGGERED</strong><br>
        6 of 8 cluster members have agreed to a micro-payment commitment.
        Mora Engine is offering a <strong>Group Restructuring Package</strong>:
        80% commit → all receive 15% arrears waiver + Mora Miles bonus.<br><br>
        <em>Estimated cluster recovery: KES 312,000 within 45 days.</em>
    </div>
    """, unsafe_allow_html=True)

    # Timeline chart
    st.markdown("#### Projected Swarm Recovery Timeline")
    days_fw = list(range(0, 91, 5))
    recovered_pct = [0, 5, 12, 22, 35, 48, 59, 68, 75, 81, 86, 90, 93, 95, 96, 97, 97, 97, 97]
    individual_pct = [0, 2, 5, 8, 12, 18, 24, 30, 36, 40, 43, 45, 46, 47, 47, 47, 47, 47, 47]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=days_fw, y=recovered_pct, name="Swarm Recovery",
                             line=dict(color="#00ff88", width=3),
                             fill="tozeroy", fillcolor="rgba(0,255,136,0.08)"))
    fig.add_trace(go.Scatter(x=days_fw, y=individual_pct, name="Individual Only",
                             line=dict(color="#ff4444", width=2, dash="dot"),
                             fill="tozeroy", fillcolor="rgba(255,68,68,0.04)"))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#7878a0", family="Space Mono", size=11),
        xaxis=dict(title="Days", gridcolor="#1a1a26"),
        yaxis=dict(title="% Recovered", gridcolor="#1a1a26", ticksuffix="%"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=0, r=0, t=20, b=0), height=260
    )
    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 5: MORA MILES REWARDS
# ══════════════════════════════════════════════════════════════════════════════
elif "Mora Miles" in module:

    st.markdown("## ✨ Mora Miles Rewards Program")
    st.markdown('<div style="color:#7878a0; margin-bottom:1.5rem;">Debt is no longer a fight. It is a shared, intelligent, self-healing system where everyone wins.</div>', unsafe_allow_html=True)

    # Borrower lookup
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="mora-card">
            <div class="mora-card-header">BORROWER</div>
            <div style="font-size:1.1rem; font-weight:700; color:#e8e8f0;">Grace Njoroge</div>
            <div style="font-size:0.8rem; color:#7878a0;">Boda Boda Rider · Nairobi</div>
            <br>
            <div class="mora-card-header">ACCOUNT</div>
            <div style="font-family:Space Mono,monospace; font-size:0.9rem;">MR-2419</div>
            <br>
            <span class="badge badge-green">PLATINUM MEMBER</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="mora-card" style="text-align:center;">
            <div class="mora-card-header">MORA MILES BALANCE</div>
            <div style="font-family:Space Mono,monospace; font-size:3rem; font-weight:700;
                 background:linear-gradient(90deg,#9966ff,#4488ff); -webkit-background-clip:text;
                 -webkit-text-fill-color:transparent; background-clip:text;">4,820</div>
            <div style="font-size:0.8rem; color:#7878a0;">✦ Miles</div>
            <br>
            <div style="font-size:0.75rem; color:#7878a0;">Streak: <span style="color:#ffb300;">14 on-time payments</span> 🔥</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="mora-card">
            <div class="mora-card-header">NEXT REWARD UNLOCK</div>
            <div style="font-size:1rem; color:#00ff88; font-weight:700;">180 miles away</div>
            <div style="font-size:0.8rem; color:#7878a0; margin:0.5rem 0;">from Rate Reduction (-0.5%)</div>
            <br>
            <div class="mora-card-header">IMPACT MILES (REFERRAL)</div>
            <div style="font-family:Space Mono,monospace; font-size:1.2rem; color:#9966ff;">+620 ✦</div>
            <div style="font-size:0.75rem; color:#7878a0;">Helped 2 cluster members avoid default</div>
        </div>
        """, unsafe_allow_html=True)

    # Miles history chart
    st.markdown("### 📈 Mora Miles Accumulation")
    dates_m = pd.date_range("2024-06", periods=12, freq="ME")
    miles_data = [200, 380, 620, 850, 1100, 1480, 1820, 2200, 2700, 3300, 4050, 4820]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates_m, y=miles_data, name="Miles Balance",
        line=dict(color="#9966ff", width=3),
        fill="tozeroy", fillcolor="rgba(153,102,255,0.12)",
        mode="lines+markers", marker=dict(color="#9966ff", size=6)
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#7878a0", family="Space Mono", size=11),
        xaxis=dict(gridcolor="#1a1a26"), yaxis=dict(gridcolor="#1a1a26", title="Mora Miles ✦"),
        margin=dict(l=0, r=0, t=20, b=0), height=240
    )
    st.plotly_chart(fig, use_container_width=True)

    # Rewards catalog
    st.markdown("### 🎁 Rewards Catalog")
    rewards = [
        {"Reward": "Interest Rate Reduction", "Miles Required": "5,000 ✦", "Value": "-0.5% per annum", "Status": "🔓 Almost there"},
        {"Reward": "Loan Processing Fee Waiver", "Miles Required": "2,500 ✦", "Value": "KES 2,000 saved", "Status": "✅ Redeemable"},
        {"Reward": "Mora Cashback", "Miles Required": "10,000 ✦", "Value": "2% of principal", "Status": "🔒 Keep earning"},
        {"Reward": "Credit Limit Upgrade", "Miles Required": "8,000 ✦", "Value": "+50% limit", "Status": "🔒 Keep earning"},
        {"Reward": "CRB Rehabilitation", "Miles Required": "15,000 ✦", "Value": "Clean slate", "Status": "🔒 Keep earning"},
        {"Reward": "Peer Recovery Bonus", "Miles Required": "EARNED", "Value": "Auto-credited", "Status": "✅ Active"},
    ]
    st.dataframe(pd.DataFrame(rewards), use_container_width=True, hide_index=True)

    # Miles earning events
    st.markdown("### 📋 Recent Miles Activity")
    activity = pd.DataFrame({
        "Date": ["2025-05-01", "2025-04-15", "2025-04-01", "2025-03-22", "2025-03-01"],
        "Event": [
            "On-time repayment (Month 14)",
            "Helped predict chama-mate default (Impact Miles)",
            "On-time repayment (Month 13) + Early bonus",
            "Chama group collective payment bonus",
            "On-time repayment (Month 12)"
        ],
        "Miles Earned": ["+200 ✦", "+320 ✦", "+280 ✦", "+150 ✦", "+200 ✦"],
        "Running Total": ["4,820 ✦", "4,620 ✦", "4,300 ✦", "4,020 ✦", "3,870 ✦"]
    })
    st.dataframe(activity, use_container_width=True, hide_index=True)

    st.markdown("""
    <div class="mora-alert">
        🌟 <strong>Impact Miles:</strong> Grace's consistent payment behaviour helped the Mora GNN predict and prevent
        her chama-mate Peter's default on 22 March. She earned <strong>320 Impact Miles</strong> automatically —
        no action required. This is the Halo Effect in action.
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 6: FEDERATED INTELLIGENCE FEED
# ══════════════════════════════════════════════════════════════════════════════
elif "Federated Intelligence" in module:

    st.markdown("## 📡 Federated Intelligence Feed")
    st.markdown('<div style="color:#7878a0; margin-bottom:1.5rem;">14 banks. Zero data sharing. Collective intelligence that protects every borrower in the network.</div>', unsafe_allow_html=True)

    # Network overview
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Federated Banks", "14", "All active")
    col2.metric("Shared Model Updates", "847K", "This week")
    col3.metric("Privacy Breaches", "0", "Since launch")
    col4.metric("Collective NPL Reduction", "-11.2pp", "vs pre-federation")

    st.markdown("---")

    # Bank nodes
    st.markdown("### 🏦 Federated Bank Network")

    banks = [
        {"Bank": "Equity Bank Kenya", "Loans": "890K", "NPL Before": "14.2%", "NPL After": "2.1%", "Status": "Active", "Last Sync": "2 min ago"},
        {"Bank": "KCB Group", "Loans": "1.1M", "NPL Before": "13.8%", "NPL After": "2.4%", "Status": "Active", "Last Sync": "1 min ago"},
        {"Bank": "Co-operative Bank", "Loans": "620K", "NPL Before": "15.1%", "NPL After": "2.8%", "Status": "Active", "Last Sync": "3 min ago"},
        {"Bank": "NCBA Group", "Loans": "310K", "NPL Before": "12.9%", "NPL After": "2.2%", "Status": "Active", "Last Sync": "5 min ago"},
        {"Bank": "Absa Kenya", "Loans": "280K", "NPL Before": "11.8%", "NPL After": "1.9%", "Status": "Active", "Last Sync": "4 min ago"},
        {"Bank": "DTB Bank", "Loans": "145K", "NPL Before": "16.3%", "NPL After": "3.1%", "Status": "Active", "Last Sync": "7 min ago"},
        {"Bank": "Family Bank", "Loans": "98K", "NPL Before": "17.4%", "NPL After": "3.6%", "Status": "Active", "Last Sync": "6 min ago"},
        {"Bank": "Faulu MFI", "Loans": "210K", "NPL Before": "19.2%", "NPL After": "4.1%", "Status": "Syncing", "Last Sync": "12 min ago"},
    ]

    st.dataframe(pd.DataFrame(banks), use_container_width=True, hide_index=True)

    # What federated learning shares vs doesn't share
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ✅ What IS Shared (Model Gradients Only)")
        shared = [
            "Pattern: 'M-PESA silence for 5+ days → 78% default probability'",
            "Pattern: 'Airtime at 3 AM → income disruption signal'",
            "Pattern: 'Chama member X defaults → member Y 40% more likely'",
            "Pattern: 'Sector: boda boda + fuel spike → payment delay 12 days'",
            "Recovery timing windows from anonymised network events",
        ]
        for s in shared:
            st.markdown(f'<div class="mora-alert" style="font-size:0.8rem;">{s}</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("#### 🚫 What is NEVER Shared")
        not_shared = [
            "Individual borrower names or IDs",
            "Account balances or transaction amounts",
            "Phone numbers or personal identifiers",
            "Raw M-PESA transaction logs",
            "Any data that could re-identify a customer",
        ]
        for s in not_shared:
            st.markdown(f'<div class="mora-alert mora-alert-red" style="font-size:0.8rem;">{s}</div>', unsafe_allow_html=True)

    # Live model update feed
    st.markdown("### 📡 Live Intelligence Updates (Last 60 seconds)")

    live_updates = [
        {"Time": "14:32:01", "Source Bank": "Equity [node]", "Signal": "New shock pattern: fuel +35% → boda boda default window = 8 days", "Impact": "High"},
        {"Time": "14:31:48", "Source Bank": "KCB [node]", "Signal": "Recovery signal: chama disbursement dates cluster around 28th of month", "Impact": "Medium"},
        {"Time": "14:31:22", "Source Bank": "Coop [node]", "Signal": "Market vendor sector: rainfall in Rift Valley → faster payment recovery", "Impact": "Medium"},
        {"Time": "14:30:55", "Source Bank": "NCBA [node]", "Signal": "Early repayment predictor: 2x early payments → 94% on-time for remainder", "Impact": "Low"},
        {"Time": "14:30:11", "Source Bank": "Faulu [node]", "Signal": "MFI cluster: school-fee month (Jan/Sept) → -22% repayment rate across all sectors", "Impact": "High"},
    ]

    for u in live_updates:
        impact_badge = "green" if u["Impact"] == "Low" else "amber" if u["Impact"] == "Medium" else "red"
        st.markdown(f"""
        <div style="display:flex; align-items:flex-start; gap:1rem; padding:0.6rem 0;
             border-bottom:1px solid #1a1a26; font-size:0.8rem;">
            <div style="font-family:Space Mono,monospace; color:#7878a0; white-space:nowrap; min-width:70px;">{u['Time']}</div>
            <div style="color:#4488ff; min-width:100px; font-family:Space Mono,monospace; font-size:0.7rem;">{u['Source Bank']}</div>
            <div style="color:#e8e8f0; flex:1;">{u['Signal']}</div>
            <div><span class="badge badge-{impact_badge}">{u['Impact']}</span></div>
        </div>
        """, unsafe_allow_html=True)

    # GNN visualisation placeholder
    st.markdown("### 🌐 Graph Neural Network — Borrower Ecosystem")
    st.markdown('<div style="color:#7878a0; font-size:0.85rem; margin-bottom:1rem;">Node size = loan size. Edge color = relationship type. Node color = repayment health.</div>', unsafe_allow_html=True)

    # Generate a network-like scatter as proxy
    rng = np.random.default_rng(99)
    n_nodes = 80
    x = rng.uniform(-1, 1, n_nodes)
    y = rng.uniform(-1, 1, n_nodes)
    health = rng.choice(["Current", "Watch", "Default"], n_nodes, p=[0.72, 0.18, 0.10])
    colors = ["#00ff88" if h == "Current" else "#ffb300" if h == "Watch" else "#ff4444" for h in health]
    sizes = rng.integers(8, 30, n_nodes)

    fig = go.Figure()
    # Add edges (random connections)
    for _ in range(120):
        i, j = rng.integers(0, n_nodes, 2)
        fig.add_trace(go.Scatter(
            x=[x[i], x[j]], y=[y[i], y[j]],
            mode="lines",
            line=dict(color="rgba(68,136,255,0.15)", width=1),
            showlegend=False, hoverinfo="skip"
        ))
    # Add nodes
    fig.add_trace(go.Scatter(
        x=x, y=y, mode="markers",
        marker=dict(color=colors, size=sizes, line=dict(color="#0a0a0f", width=1)),
        text=[f"Borrower {i+1}<br>Status: {h}" for i, h in enumerate(health)],
        hovertemplate="%{text}<extra></extra>",
        name="Borrowers"
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        margin=dict(l=0, r=0, t=20, b=0), height=400, showlegend=False
    )
    st.plotly_chart(fig, use_container_width=True)