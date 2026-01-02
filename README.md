# 👁️ TRINETRA: IoT Honeypot & Real-Time Forensics

TRINETRA ek advanced IoT security system hai jo attackers ko trap karne aur unki live monitoring karne ke liye banaya gaya hai. Ye ek decoy (Honeypot) create karta hai jo hackers ko akarsit karta hai aur jaise hi wo attack karte hain, ye unki poori "Janam Kundali" (IP, MAC, Location, Credentials) nikal leta hai.

## 🚀 Features
- **Live Network Pulse:** Real-time traffic monitoring graph.
- **High Alert Animation:** Attack hone par turant laal blinking warning system.
- **Attacker History Matrix:** Pichle saare attacks ka permanent database record.
- **One-Click Startup:** `trinetra.sh` script ke zariye automated setup.
- **Dynamic IP Detection:** Naye Wi-Fi par bina kisi change ke khud link update kar deta hai.

## 🛠️ Project Structure
- `agent.py`: Backend system jo port 8080 par attack trap karta hai.
- `dashboard.py`: Streamlit-based frontend jo live surveillance dikhata hai.
- `trinetra.sh`: Automation script system ko start karne ke liye.
- `attack_log.txt`: Forensic data store karne wali file.

## 🖥️ How to Run
1. Kali Linux terminal kholiye.
2. `trinetra` folder mein jayein: `cd ~/Desktop/trinetra`
3. System start karein: `./trinetra.sh`
4. Browser mein jo Link (IP:8080) dikhe, use target ko bhein.

## ⚠️ Disclaimer
This project is for educational purposes only. Unauthorized use on networks without permission is strictly prohibited.
