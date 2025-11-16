# app.py - AESTHETIC, MODERN, SCROLLABLE, FULLY WORKING (Error Fixed!)
import streamlit as st
from agents import DataCollectorAgent, AnalysisAgent, ResponseAgent
from utils import create_thumbnail, create_card
import os
import time

# === Generate Images (First Run) ===
if not os.path.exists("static/thumbnail.png"):
    create_thumbnail()
    create_card()

# === Page Setup ===
st.set_page_config(
    page_title="EcoGuardian",
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# === BEAUTIFUL CSS (Animated Gradient + Glass Cards) ===
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
        color: white;
        padding: 2rem;
        min-height: 100vh;
    }
    @keyframes gradient {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    .title {
        font-size: 3.5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #00ff88, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 20px 0;
        text-shadow: 0 0 20px rgba(0,255,136,0.3);
    }
    .tagline {
        text-align: center;
        font-size: 1.3rem;
        color: #a0f7c8;
        font-style: italic;
        margin-bottom: 30px;
    }
    .stButton > button {
        background: linear-gradient(45deg, #00c853, #64dd17);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 12px 28px;
        font-weight: bold;
        width: 100%;
        box-shadow: 0 4px 15px rgba(0,200,83,0.4);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 25px rgba(0,200,83,0.6);
    }
    .card {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 20px;
        margin: 15px 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    .card:hover {
        transform: translateY(-8px);
    }
    .earth {
        display: block;
        margin: 0 auto 20px;
        border-radius: 50%;
        box-shadow: 0 0 40px #00ff88;
        animation: float 6s ease-in-out infinite;
    }
    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    .stTextInput > div > div > input,
    .stTextArea > div > textarea {
        background: rgba(255, 255, 255, 0.1) !important;
        color: white !important;
        border: 2px solid #00ff88 !important;
        border-radius: 12px !important;
    }
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.1);
        color: white;
    }
    .result {
        margin-top: 40px;
        padding-top: 20px;
        border-top: 2px dashed #00ff88;
    }
</style>
""", unsafe_allow_html=True)

# === HEADER (Fixed Image Parameter) ===
st.image("https://media.giphy.com/media/xT9IgIc0lryrxvqVGM/giphy.gif", width=160, output_format="auto", use_column_width=True)
st.markdown("<div class='title'>EcoGuardian</div>", unsafe_allow_html=True)
st.markdown("<div class='tagline'>AI Agents for a Sustainable Planet</div>", unsafe_allow_html=True)

# === SIDEBAR ===
with st.sidebar:
    st.image("static/card.png", use_column_width=True)
    st.markdown("### Controls")
    if st.button("🌙 Dark Mode"):
        st.rerun()

# === MAIN FORM ===
st.markdown("### Report an Environmental Threat")

location = st.text_input(
    "Location",
    placeholder="e.g., Taj Mahal, Agra",
    help="Type any real place"
)

# === REAL IMAGES ===
if location and len(location) > 3:
    loc = location.replace(" ", "+")
    sat = f"https://maps.googleapis.com/maps/api/staticmap?center={loc}&zoom=15&size=600x300&maptype=satellite"
    street = f"https://maps.googleapis.com/maps/api/streetview?size=600x300&location={loc}"
    
    c1, c2 = st.columns(2)
    with c1:
        st.image(sat, caption="Satellite View", use_column_width=True)
    with c2:
        st.image(street, caption="Street View", use_column_width=True)

# === FORM ===
with st.form("report_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        issue = st.selectbox("Issue Type", [
            "Plastic Pollution", "Illegal Dumping", "Deforestation",
            "Water Contamination", "Air Pollution"
        ])
    with c2:
        urgency = st.slider("Urgency", 1, 5, 3, help="1 = Low, 5 = Critical")

    desc = st.text_area("Description", placeholder="Describe what you saw...")
    photo = st.checkbox("Include photo (simulated)")

    c_voice, c_submit = st.columns([1, 3])
    with c_voice:
        if st.form_submit_button("Voice"):
            st.info("Voice input activated (type below)")
    with c_submit:
        submitted = st.form_submit_button("Submit Report", use_container_width=True)

# === PROCESS & RESULTS ===
if submitted and location:
    with st.spinner("AI Agents Processing..."):
        time.sleep(2.5)

        # === AI Agents ===
        collector = DataCollectorAgent()
        data = collector.collect({"location": location, "desc": desc, "photo": photo})
        analyzer = AnalysisAgent()
        analysis = analyzer.analyze(data)
        analysis["severity"] = ["Low", "Medium", "High", "Critical", "Emergency"][urgency-1]
        responder = ResponseAgent()
        actions = responder.respond(analysis)

    # === SUCCESS EFFECTS ===
    st.balloons()
    st.success("Report Processed Successfully!")

    # === RESULTS SECTION ===
    st.markdown("<div class='result'>", unsafe_allow_html=True)
    st.markdown("### AI Agent Response")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div class='card'>
            <h4>Data Collector</h4>
            <p><b>Location:</b> {data['location']}</p>
            <p><b>Photo:</b> {'Yes' if photo else 'No'}</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        color = "red" if urgency >= 4 else "orange" if urgency >= 3 else "#b2ff59"
        st.markdown(f"""
        <div class='card'>
            <h4>Analysis Agent</h4>
            <p><b>Threat:</b> {analysis['threat']}</p>
            <p><b>Severity:</b> <span style='color:{color}; font-weight:bold'>{analysis['severity']}</span></p>
            <p><b>Risk Score:</b> {analysis['risk_score']}/100</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class='card'>
            <h4>Response Agent</h4>
            <p><b>Actions:</b> {len(actions)}</p>
            <p><b>Time:</b> {time.strftime('%I:%M %p')}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Actions Taken")
    for action in actions:
        st.markdown(f"✅ {action}")

    st.markdown("</div>", unsafe_allow_html=True)

    # === AUTO SCROLL TO RESULTS ===
    js = '''
    <script>
        window.parent.document.querySelector('section.main').scrollTo({
            top: document.body.scrollHeight,
            behavior: 'smooth'
        });
    </script>
    '''
    st.components.v1.html(js, height=0)

st.caption("© 2025 EcoGuardian | AI for Good | Made with ❤️ in India") 