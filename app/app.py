# app/app.py
import sys
from pathlib import Path

# Ensure project root is on sys.path so sibling packages like `backend` can be imported
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import pandas as pd
from backend.pairer import Participant, make_pairs
from backend.mailer import Mailer

st.set_page_config(page_title="Secret Santa 🎁", page_icon="🎄", layout="wide")

st.title("🎁 Secret Santa Email Automator")
st.write("Upload participants → generate pairs → send cute emails!")

# Dry run mode toggle and input method selection
with st.sidebar:
    st.header("⚙️ Settings")
    dry_run = st.checkbox("🏜️ Dry Run (preview emails, don't send)", value=True)
    input_mode = st.radio("📥 Input Method", ["Upload CSV", "Manual Entry"])

# Initialize session state
if "manual_participants" not in st.session_state:
    st.session_state.manual_participants = []

# ============ CSV Upload Mode ============
if input_mode == "Upload CSV":
    uploaded = st.file_uploader("Upload CSV (name,email,group,wishlist)", type="csv")
    
    if uploaded:
        df = pd.read_csv(uploaded).fillna("")
        st.dataframe(df)

        participants = [
            Participant(
                row["name"], row["email"],
                row.get("group", ""),
                row.get("wishlist", "")
            )
            for _, row in df.iterrows()
        ]

        if st.button("Generate Secret Santa Pairs"):
            try:
                pairs = make_pairs(participants)
                st.success("Pairs generated!")
                st.write(pairs)
                st.session_state.pairs = pairs
                st.session_state.df = df
            except Exception as e:
                st.error(str(e))

# ============ Manual Entry Mode ============
else:
    st.subheader("👥 Add Participants Manually")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        name = st.text_input("Name", key="name_input")
    with col2:
        email = st.text_input("Email", key="email_input")
    with col3:
        group = st.text_input("Group (optional)", key="group_input", value="")
    with col4:
        wishlist = st.text_input("Wishlist (optional)", key="wishlist_input", value="")
    
    col_a, col_b = st.columns([1, 4])
    with col_a:
        if st.button("➕ Add Participant"):
            if name and email:
                st.session_state.manual_participants.append({
                    "name": name,
                    "email": email,
                    "group": group,
                    "wishlist": wishlist
                })
                st.success(f"Added {name}!")
                st.rerun()
            else:
                st.error("Name and email are required!")
    
    if st.session_state.manual_participants:
        st.subheader("📋 Participants List")
        df_manual = pd.DataFrame(st.session_state.manual_participants)
        st.dataframe(df_manual, use_container_width=True)
        
        col_x, col_y, col_z = st.columns([1, 1, 2])
        with col_x:
            if st.button("🗑️ Clear All"):
                st.session_state.manual_participants = []
                st.rerun()
        
        with col_y:
            if st.button("🎲 Generate Pairs"):
                try:
                    participants = [
                        Participant(p["name"], p["email"], p.get("group", ""), p.get("wishlist", ""))
                        for p in st.session_state.manual_participants
                    ]
                    pairs = make_pairs(participants)
                    st.success("Pairs generated!")
                    st.write(pairs)
                    st.session_state.pairs = pairs
                    st.session_state.df = df_manual
                except Exception as e:
                    st.error(str(e))

# ============ Email Preview & Send ============
if "pairs" in st.session_state:
    st.subheader("Email Preview")

    html = open("app/templates/email_template.html", encoding="utf-8").read()
    sample_giver = list(st.session_state.pairs.keys())[0]
    sample_receiver = st.session_state.pairs[sample_giver]

    preview_html = html.replace("{giver_name}", sample_giver).replace("{receiver_name}", sample_receiver).replace("{wishlist}", "Surprise!")
    st.markdown(
        preview_html,
        unsafe_allow_html=True
    )

    if st.button("Send Emails"):
        mailer = Mailer()
        pairs = st.session_state.pairs
        df = st.session_state.df

        for giver, receiver in pairs.items():
            giver_row = df[df.name == giver].iloc[0].to_dict()
            receiver_row = df[df.name == receiver].iloc[0].to_dict()

            email_html = html.replace("{giver_name}", giver).replace("{receiver_name}", receiver).replace("{wishlist}", receiver_row.get("wishlist", "No wishlist given"))
            
            if dry_run:
                st.info(f"📧 [DRY RUN] Would send to {giver_row['email']}")
                with st.expander(f"Preview for {giver}"):
                    st.markdown(email_html, unsafe_allow_html=True)
            else:
                mailer.send(
                    giver_row["email"],
                    "Your Secret Santa 🎁",
                    email_html
                )

        if dry_run:
            st.warning("🏜️ Dry run complete! Turn off 'Dry Run' in settings to actually send emails.")
        else:
            st.success("All emails sent! 🎄✨")
