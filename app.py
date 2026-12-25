import streamlit as st
import plotly.graph_objects as go
import base64
import os

# 1. Page Configuration
st.set_page_config(
    page_title="PUBG Game Winner Prediction",
    page_icon="🎮",
    layout="wide"
)

# 2. Load Local 3D Background Image & Custom CSS
def set_bg_image(image_name):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(base_dir, image_name)

    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()
        ext = image_name.split(".")[-1].lower()
        bg_style = f'url("data:image/{ext};base64,{encoded}")'
    else:
        bg_style = "radial-gradient(circle at top, #1E293B, #090D16)"

    st.markdown(
        f"""
        <style>
        /* Main Background Container */
        [data-testid="stAppViewContainer"] {{
            background-image: linear-gradient(rgba(10, 14, 23, 0.72), rgba(10, 14, 23, 0.88)), {bg_style};
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
            color: #FFFFFF;
        }}

        [data-testid="stHeader"] {{
            background: rgba(0, 0, 0, 0);
        }}

        /* Main Title Styling */
        .main-title {{
            text-align: center;
            font-size: 3rem;
            font-weight: 800;
            color: #F2A900;
            text-transform: uppercase;
            letter-spacing: 2px;
            text-shadow: 0px 4px 15px rgba(242, 169, 0, 0.5);
            margin-bottom: 0px;
        }}

        .sub-title {{
            text-align: center;
            font-size: 1.2rem;
            color: #CBD5E1;
            margin-bottom: 30px;
        }}

        /* Column Headers */
        .section-header {{
            color: #F2A900;
            font-size: 1.3rem;
            font-weight: 700;
            border-bottom: 2px solid #F2A900;
            padding-bottom: 5px;
            margin-bottom: 15px;
        }}

        label {{
            color: #E2E8F0 !important;
            font-weight: 600 !important;
        }}

        div[data-baseweb="input"], div[data-baseweb="select"] {{
            background-color: rgba(15, 23, 42, 0.85) !important;
            border: 1px solid #334155 !important;
            border-radius: 8px !important;
            color: white !important;
        }}

        /* Full-Width Predict Button */
        div.stButton > button {{
            width: 100% !important;
            background: linear-gradient(90deg, #F2A900 0%, #D97706 100%);
            color: #000000 !important;
            font-weight: 800 !important;
            font-size: 1.2rem !important;
            padding: 0.8rem 1rem !important;
            border-radius: 10px !important;
            border: none !important;
            text-transform: uppercase;
            letter-spacing: 1px;
            box-shadow: 0px 4px 20px rgba(242, 169, 0, 0.4);
            margin-top: 15px;
        }}

        /* Prediction Result Card */
        .result-card {{
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.92) 0%, rgba(30, 41, 59, 0.92) 100%);
            border: 2px solid #F2A900;
            border-radius: 16px;
            padding: 30px;
            text-align: center;
            box-shadow: 0px 10px 30px rgba(0, 0, 0, 0.7);
            margin-top: 20px;
        }}
        .result-label {{
            color: #94A3B8;
            font-size: 1.1rem;
            text-transform: uppercase;
            letter-spacing: 1.5px;
        }}
        .result-value {{
            color: #F2A900;
            font-size: 4rem;
            font-weight: 900;
            margin: 10px 0;
        }}
        .result-sub {{
            color: #E2E8F0;
            font-size: 1rem;
        }}

        /* Style Native Streamlit Bordered Container as Pro Dashboard Box */
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: rgba(11, 15, 25, 0.94) !important;
            border: 2px solid #F2A900 !important;
            border-radius: 16px !important;
            padding: 20px !important;
            margin-top: 20px !important;
            box-shadow: 0px 12px 35px rgba(0, 0, 0, 0.85) !important;
        }}

        /* Style Metric Cards inside Dashboard */
        [data-testid="stMetric"] {{
            background: linear-gradient(145deg, #161E31, #0F172A);
            border: 1px solid #334155;
            border-top: 3px solid #F2A900;
            border-radius: 12px;
            padding: 15px;
        }}
        [data-testid="stMetricLabel"] {{
            color: #94A3B8 !important;
            font-weight: 700 !important;
        }}
        [data-testid="stMetricValue"] {{
            color: #FFFFFF !important;
            font-weight: 800 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg_image("pubg.jpg")

# 3. Header Section
st.markdown('<div class="main-title">🎮 PUBG Game Winner Prediction</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Enter Player Battle Statistics to Predict Final Win Placement</div>', unsafe_allow_html=True)

# 4. Balanced 3-Column Inputs (8 rows in each column)
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown('<div class="section-header">⚔️ Combat & Kills</div>', unsafe_allow_html=True)
    kills = st.number_input("Kills", min_value=0, max_value=60, value=1, step=1)
    damage_dealt = st.number_input("Damage Dealt", min_value=0.0, max_value=10000.0, value=100.00, step=10.0)
    headshot_kills = st.number_input("Headshot Kills", min_value=0, max_value=50, value=0, step=1)
    assists = st.number_input("Assists", min_value=0, max_value=30, value=0, step=1)
    dbnos = st.number_input("DBNOs (Knocks)", min_value=0, max_value=50, value=0, step=1)
    kill_streaks = st.number_input("Kill Streaks", min_value=0, max_value=20, value=0, step=1)
    longest_kill = st.number_input("Longest Kill (m)", min_value=0.0, max_value=2000.0, value=0.00, step=5.0)
    road_kills = st.number_input("Road Kills", min_value=0, max_value=20, value=0, step=1)

with col2:
    st.markdown('<div class="section-header">🏃 Movement & Survival</div>', unsafe_allow_html=True)
    walk_distance = st.number_input("Walk Distance (m)", min_value=0.0, max_value=20000.0, value=1000.00, step=50.0)
    ride_distance = st.number_input("Ride Distance (m)", min_value=0.0, max_value=30000.0, value=0.00, step=50.0)
    swim_distance = st.number_input("Swim Distance (m)", min_value=0.0, max_value=5000.0, value=0.00, step=10.0)
    boosts = st.number_input("Boosts Used", min_value=0, max_value=30, value=0, step=1)
    heals = st.number_input("Heals Used", min_value=0, max_value=50, value=0, step=1)
    revives = st.number_input("Revives", min_value=0, max_value=20, value=0, step=1)
    weapons_acquired = st.number_input("Weapons Acquired", min_value=0, max_value=50, value=3, step=1)
    vehicle_destroys = st.number_input("Vehicle Destroys", min_value=0, max_value=10, value=0, step=1)

with col3:
    st.markdown('<div class="section-header">🏆 Match & Rank Info</div>', unsafe_allow_html=True)
    match_type = st.selectbox(
        "Match Type",
        ("squad-fpp", "duo-fpp", "solo-fpp", "squad", "duo", "solo", "crashfpp", "flaretpp")
    )
    kill_place = st.number_input("Kill Place", min_value=1, max_value=100, value=50, step=1)
    max_place = st.number_input("Max Place", min_value=1, max_value=100, value=50, step=1)
    num_groups = st.number_input("Number of Groups", min_value=1, max_value=100, value=50, step=1)
    match_duration = st.number_input("Match Duration (sec)", min_value=0, max_value=3000, value=1500, step=50)
    rank_points = st.number_input("Rank Points", min_value=-1, max_value=5000, value=1000, step=10)
    kill_points = st.number_input("Kill Points", min_value=0, max_value=3000, value=0, step=10)
    win_points = st.number_input("Win Points", min_value=0, max_value=3000, value=0, step=10)

# 5. Full-Width Prediction Button & Output Card
st.markdown("---")
predict_clicked = st.button("🎯 PREDICT WIN PLACEMENT", use_container_width=True)

if predict_clicked:
    # Replace this value with your actual ML model prediction
    prediction = 59.01

    # Result Card
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">🏆 Predicted Win Placement</div>
            <div class="result-value">{prediction:.2f}%</div>
            <div class="result-sub">Estimated Final Placement Percentage</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.progress(min(int(prediction), 100))

    # 6. Pro Telemetry Dashboard Container with Round Charts
    total_distance = walk_distance + ride_distance + swim_distance
    total_supplies = boosts + heals
    headshot_pct = (headshot_kills / kills * 100) if kills > 0 else 0.0
    combat_score = min(int((kills * 15) + (damage_dealt / 10)), 100)

    if prediction >= 75:
        tier_label = "👑 Chicken Dinner Contender"
    elif prediction >= 45:
        tier_label = "🔥 Top 10 Tactical Survivor"
    else:
        tier_label = "⚔️ Early/Mid-Game Fighter"

    with st.container(border=True):
        st.subheader(f"📊 Match Telemetry & Performance Dashboard  |  {tier_label}")
        st.divider()

        # 4 Equal KPI Metric Boxes in 1 Row
        m1, m2, m3, m4 = st.columns(4)
        m1.metric(label="🏃 Total Distance", value=f"{total_distance:.0f} m")
        m2.metric(label="⚔️ Combat Rating", value=f"{combat_score} / 100")
        m3.metric(label="🎯 Headshot Rate", value=f"{headshot_pct:.1f}%")
        m4.metric(label="💊 Heals & Boosts", value=f"{total_supplies} Used")

        st.markdown("<br>", unsafe_allow_html=True)
# 2 Side-by-Side Round Charts inside the Dashboard Box
        chart_col1, chart_col2 = st.columns(2, gap="large")

        with chart_col1:
            fig_donut = go.Figure()
            fig_donut.add_trace(go.Pie(
                labels=("Walk Distance", "Ride Distance", "Swim Distance"),
                values=(max(walk_distance, 1), ride_distance, swim_distance),
                hole=0.55,
                marker=dict(colors=("#F2A900", "#38BDF8", "#10B981"), line=dict(color="#0B0F19", width=2)),
                textinfo="label+percent",
                textfont=dict(color="#FFFFFF", size=12)
            ))
            fig_donut.update_layout(
                title=dict(text="🍩 MOVEMENT DISTRIBUTION", font=dict(color="#F2A900", size=16)),
                paper_bgcolor="rgba(15, 23, 42, 0.85)",
                showlegend=False,
                height=320,
                margin=dict(l=20, r=20, t=50, b=20)
            )
            st.plotly_chart(fig_donut, use_container_width=True)

        with chart_col2:
            mobility_score = min(int((total_distance / 4500) * 100), 100)
            survival_score = min(int((match_duration / 1800) * 100), 100)
            supply_score = min(int(total_supplies * 15), 100)
            loot_score = min(int(weapons_acquired * 15), 100)

            fig_skill = go.Figure()
            fig_skill.add_trace(go.Pie(
                labels=("Combat", "Mobility", "Survival", "Supplies", "Loot"),
                values=(max(combat_score, 5), max(mobility_score, 5), max(survival_score, 5), max(supply_score, 5), max(loot_score, 5)),
                hole=0.55,
                marker=dict(colors=("#EF4444", "#F2A900", "#10B981", "#38BDF8", "#A855F7"), line=dict(color="#0B0F19", width=2)),
                textinfo="label+percent",
                textfont=dict(color="#FFFFFF", size=12)
            ))
            fig_skill.update_layout(
                title=dict(text="🎯 PLAYER SKILL RING", font=dict(color="#F2A900", size=16)),
                paper_bgcolor="rgba(15, 23, 42, 0.85)",
                showlegend=False,
                height=320,
                margin=dict(l=20, r=20, t=50, b=20)
            )
            st.plotly_chart(fig_skill, use_container_width=True)