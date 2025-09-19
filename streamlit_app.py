import streamlit as st
from mock_exa import mock_search
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="Exa Real-Time Alerts", layout="wide")
st.title("Exa Real-Time Alert System (Demo)")
st.write("Showcasing how Exa could deliver **real-time, meaning-aware alerts.**")

# ----------------------------
# Session State Init
# ----------------------------
if "subscriptions" not in st.session_state:
    st.session_state.subscriptions = {}

if "last_results" not in st.session_state:
    st.session_state.last_results = {}

if "seen" not in st.session_state:
    st.session_state["seen"] = set()

# ----------------------------
# Sidebar Navigation
# ----------------------------
page = st.sidebar.radio("Navigation", ["Home", "Subscriptions"])

if page == "Home":
    st.sidebar.header("How to Use")
    st.sidebar.info(
        "1. Enter a topic under **Subscriptions**.\n"
        "2. Click *Subscribe*.\n"
        "3. Results auto-refresh every set interval.\n"
        "4. New results are highlighted with 🆕."
    )

    st.header("Your Topics")
    if not st.session_state.subscriptions:
        st.info("No topics yet. Subscribe from the sidebar ")
    else:
        for t in st.session_state.subscriptions:
            st.success(f"{t}")

# ----------------------------
# Subscription Page
# ----------------------------
if page == "Subscriptions":
    st.sidebar.header("Add Subscription")
    topic = st.sidebar.text_input("Enter a topic (e.g. 'Generative AI safety')")
    if st.sidebar.button("Subscribe"):
        if topic and topic not in st.session_state.subscriptions:
            st.session_state.subscriptions[topic] = datetime.now().strftime("%H:%M:%S")
            st.success(f"Subscribed to {topic}")

    # Auto-refresh controls
    interval_map = {"30s": 30, "60s": 60, "120s": 120}
    choice = st.sidebar.selectbox("Auto-refresh interval", options=list(interval_map.keys()), index=1)
    if st.sidebar.checkbox("Enable Auto-refresh", value=True):
        st_autorefresh(interval=interval_map[choice] * 1000, key="data_refresh")

    # Main feed
    for topic, subscribed_at in st.session_state.subscriptions.items():
        st.subheader(f"{topic} (subscribed at {subscribed_at})")

        results = mock_search(topic, num_results=3)
        old_urls = {r["url"] for r in st.session_state.last_results.get(topic, [])}
        new_items = []

        for r in results:
            is_new = r["url"] not in old_urls
            badge = "🆕 " if is_new else ""

            # Card style display
            st.markdown(
                f"""
                <div style="padding:12px; border:1px solid #444; border-radius:10px; margin-bottom:10px;">
                    <b>{badge}<a href="{r['url']}" target="_blank">{r['title']}</a></b><br>
                    <p style="color:gray; margin:0;">{r['snippet']}</p>
                    <small>⏱ {r['timestamp']}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

            if is_new:
                new_items.append(r)

        if new_items:
            st.success(f"{len(new_items)} new results found for {topic}!")

        # Save for next refresh
        st.session_state.last_results[topic] = results

    # Last update time
    st.caption(f"⏱ Last updated at {datetime.now().strftime('%H:%M:%S')}")
