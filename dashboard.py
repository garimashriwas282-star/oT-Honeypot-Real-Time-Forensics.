import streamlit as st
import pandas as pd
import time
import os
import random
import socket
from datetime import datetime, timedelta

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="TRINETRA: WAR ROOM", layout="wide", initial_sidebar_state="expanded")

# --- AUTO-DETECT IP ---
def get_my_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except: return "127.0.0.1"

MY_IP = get_my_ip()
TRAP_LINK = f"http://{MY_IP}:8080" 

# --- FILE PATHS ---
CURRENT_DIR = os.getcwd()
LOG_FILE = os.path.join(CURRENT_DIR, "attack_log.txt")
DEVICE_FILE = os.path.join(CURRENT_DIR, "devices.csv")

# --- HACKER CSS ---
st.markdown("""
<style>
    .stApp { background-color: #000000; background-image: radial-gradient(#003300 1px, transparent 1px); background-size: 20px 20px; }
    h1, h2, h3, p, span, label, th, td { color: #00ff41 !important; font-family: 'Courier New', monospace; }
    
    /* High Alert Animation (Sirf Attack ke waqt active hoga) */
    .high-alert-active {
        background-color: #330000; border: 3px solid #ff0000; padding: 20px; color: #ff0000 !important;
        text-align: center; font-size: 24px; font-weight: bold; border-radius: 10px; margin-bottom: 25px;
        box-shadow: 0 0 20px #ff0000; animation: pulse-red 0.5s infinite;
    }
    @keyframes pulse-red {
        0% { box-shadow: 0 0 5px #ff0000; background-color: #220000; }
        100% { box-shadow: 0 0 30px #ff0000; background-color: #660000; }
    }
    .detail-card { border: 1px solid #00ff41; padding: 15px; background: rgba(0,255,65,0.05); border-radius: 5px; }
</style>
""", unsafe_allow_html=True)

# --- DATA PROCESSING ---
all_logs = []
attacker_count = 0
latest_attacker = None
is_attack_live = False

if os.path.exists(LOG_FILE):
    with open(LOG_FILE, "r") as f:
        lines = f.readlines()
        for line in lines:
            parts = line.strip().split("|")
            if len(parts) >= 7:
                all_logs.append(parts)
    
    attacker_count = len(all_logs) # Total Attackers Count

    if all_logs:
        latest_attacker = all_logs[-1]
        # Attack Alert Timing: Agar pichle 10 second me attack hua hai toh alert dikhao
        attack_time_str = latest_attacker[0] # Format expected: HH:MM:SS
        try:
            now = datetime.now()
            attack_time = datetime.strptime(attack_time_str, "%H:%M:%S").replace(year=now.year, month=now.month, day=now.day)
            if (now - attack_time).total_seconds() < 15: # 15 Seconds alert window
                is_attack_live = True
        except: pass

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("## 💀 TEAM TRINETRA")
    st.write("---")
    st.markdown("🔗 **ATTACK LINK**")
    st.code(TRAP_LINK, language="text")
    st.write(f"**IP:** {MY_IP}")
    st.write("**STATUS:** ONLINE 🟢")

# --- MAIN DASHBOARD ---
st.title("👁️ TRINETRA: LIVE SURVEILLANCE")

# 1. TOP METRICS (Added Attacker Counter)
c1, c2, c3, c4 = st.columns(4)
c1.metric("CPU LOAD", f"{random.randint(22, 45)}%", "Stable")
c2.metric("NET TRAFFIC", f"{random.randint(700, 900)} Mb/s")
c3.metric("NODES ACTIVE", "1", "Online")
c4.metric("ATTACKERS BLOCKED", attacker_count, "KILLS ACTIVE", delta_color="inverse")

# 2. NETWORK PULSE
st.subheader("📶 NETWORK PULSE")
pulse_data = pd.DataFrame({'Traffic': [random.randint(10, 80) for _ in range(60)]})
st.area_chart(pulse_data, color="#00ff41")

# 3. HIGH ALERT (Condition-based)
if is_attack_live and latest_attacker:
    st.markdown(f"""
    <div class="high-alert-active">
        🔴 HIGH ALERT: INTRUSION DETECTED FROM {latest_attacker[1]} 🔴<br>
        <span style="font-size: 14px;">TRACE-BACK INITIATED | THREAT LEVEL: CRITICAL</span>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("<p style='text-align:center; color:#004400;'>SYSTEM SECURE - NO ACTIVE THREATS</p>", unsafe_allow_html=True)

# 4. LATEST ATTACKER DETAILS
st.subheader("🚨 LATEST ATTACKER (LIVE FORENSICS)")
col1, col2, col3 = st.columns(3)
if latest_attacker:
    with col1: st.markdown(f"<div class='detail-card'><b>IDENTITY</b><br>IP: {latest_attacker[1]}<br>MAC: {latest_attacker[2]}</div>", unsafe_allow_html=True)
    with col2: st.markdown(f"<div class='detail-card'><b>TECH</b><br>Method: {latest_attacker[5]}<br>Loc: {latest_attacker[3]}</div>", unsafe_allow_html=True)
    with col3: st.markdown(f"<div class='detail-card'><b>BEHAVIOR</b><br>Creds: {latest_attacker[4]}<br>Cmd: {latest_attacker[6]}</div>", unsafe_allow_html=True)

st.divider()

# 5. CONNECTED DEVICES
st.subheader("🔌 CONNECTED DEVICES")
if os.path.exists(DEVICE_FILE):
    st.table(pd.read_csv(DEVICE_FILE))

# 6. HISTORY MATRIX
st.subheader("📊 ATTACK HISTORY MATRIX")
if all_logs:
    df = pd.DataFrame(all_logs, columns=["Time", "IP", "MAC", "Location", "Credentials", "Method", "Command"])
    st.dataframe(df.iloc[::-1], use_container_width=True)

time.sleep(2)
st.rerun()
