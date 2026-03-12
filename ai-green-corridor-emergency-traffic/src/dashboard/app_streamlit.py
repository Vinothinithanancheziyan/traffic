import streamlit as st  # type: ignore
import json
import time
import os
import sys

# Add parent dir to path to import cloud logic
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cloud.signal_planner import SignalPlanner  # type: ignore  # noqa: E402

st.set_page_config(layout="wide", page_title="AI Green Corridor NOC")

STATS_FILE = "traffic_stats.json"

st.title("🖥️ AI Green Corridor: Network Operations Center")

# Initialize planner
planner = SignalPlanner()

# Sidebar: Scenario Control
st.sidebar.title("🎮 Simulation Control")
scenario = st.sidebar.selectbox(
    "Choose Traffic Scenario",
    ["Manual (Edge)", "Normal Traffic", "Emergency Corridor"],
    index=0
)

if st.sidebar.button("Apply Scenario"):
    from simulator.scenario_manager import run_scenario
    if scenario == "Normal Traffic":
        run_scenario("normal")
    elif scenario == "Emergency Corridor":
        run_scenario("emergency_corridor")
    st.sidebar.success(f"Applied {scenario}")

# Load state
def load_state():
    if os.path.exists(STATS_FILE):
        try:
            with open(STATS_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

full_state = load_state()

# Global Emergency Policy (Network Wide)
is_emergency_active = any(
    j.get("emergency", False) 
    for j in full_state.values() 
    if isinstance(j, dict)
)

if is_emergency_active:
    st.error("🚨 EMERGENCY CORRIDOR ACTIVE: J1 → J2 → J3 🚨")
else:
    st.success("✅ Normal Operation Flow")

# Create 3 columns for J1, J2, J3
cols = st.columns(3)
junction_ids = ["J1", "J2", "J3"]

for i, jid in enumerate(junction_ids):
    with cols[i]:
        st.subheader(f"📍 Junction {jid}")
        
        j_data = full_state.get(jid)
        if isinstance(j_data, dict):
            j_state = j_data
        else:
            j_state = {"lane_counts": [0,0,0], "emergency": False}
        
        # Display Camera Frame
        frame_file = f"latest_frame_{jid}.jpg"
        if os.path.exists(frame_file):
            try:
                st.image(frame_file, caption=f"Live Feed {jid}", width="stretch")
            except Exception:
                # Handle cases where the image is being written to or is partial (corrupt)
                st.info(f"Syncing {jid} feed...")
        else:
            st.info(f"Waiting for {jid} feed...")

        # Compute and Show Signals
        signals = planner.compute_plan(j_state)
        
        st.write(f"**Lanes:** {j_state.get('lane_counts')}")
        
        # Draw Signals
        for lane_id in ["lane_0", "lane_1", "lane_2"]:
            color = signals.get(lane_id, "RED")
            color_hex = "#00FF00" if color == "GREEN" else "#FF0000" if color == "RED" else "#FFFF00"
            
            st.markdown(
                f"""
                <div style="background-color: #222; padding: 5px 15px; border-radius: 8px; margin-bottom: 5px;
                            display: flex; align-items: center; border-left: 5px solid {color_hex};">
                    <div style="width: 12px; height: 12px; border-radius: 50%;
                                background-color: {color_hex}; margin-right: 15px;
                                box-shadow: 0 0 8px {color_hex};"></div>
                    <span style="font-size: 0.9em;">{lane_id.upper()}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown("---")
st.caption("Telemetry Update Interval: 1.0s")

# Auto-refresh
time.sleep(1)
st.rerun()
