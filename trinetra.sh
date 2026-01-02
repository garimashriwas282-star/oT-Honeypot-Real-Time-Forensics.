#!/bin/bash

# Clear screen
clear
echo "==========================================="
echo "   🛡️  TRINETRA: ONE-CLICK INITIALIZE 🛡️ "
echo "==========================================="

# 1. Purane ports clean karna (Bina kisi error ke)
sudo fuser -k 8080/tcp 2>/dev/null
sudo fuser -k 8501/tcp 2>/dev/null

# 2. Naya IP Address detect karna
NEW_IP=$(hostname -I | awk '{print $1}')
echo "[+] NEW NETWORK DETECTED: $NEW_IP"

# 3. Agent (Backend) ko background mein chalu karna
sudo python3 agent.py & 
echo "[*] AGENT MONITORING PORT 8080... OK"

# 4. Dashboard (Frontend) ko chalu karna
echo "[*] LOADING WAR ROOM DASHBOARD..."
streamlit run dashboard.py --server.port 8501
