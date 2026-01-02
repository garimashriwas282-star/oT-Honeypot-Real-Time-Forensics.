import socket
import threading
import datetime
import requests
import subprocess
import os
import urllib.parse

# --- CONFIGURATION ---
BIND_IP = "0.0.0.0"
BIND_PORT = 8080  # Dashboard ke sath match hona chahiye
LOG_FILE = "attack_log.txt"

# HTML Page for Attacker
HTML_PAGE = """
<html><body style="background:#000;color:#0f0;text-align:center;font-family:monospace;">
<h1>⚠️ DARK NEXUS CONSOLE ⚠️</h1>
<form method="POST">
<input type="text" name="username" placeholder="Codename" required><br><br>
<input type="password" name="password" placeholder="Root Password" required><br><br>
<input type="text" name="command" placeholder="Exploit Command" required><br><br>
<input type="hidden" name="tool" value="Web Console Exploit">
<button type="submit" style="background:#0f0;padding:10px;">LAUNCH ATTACK</button>
</form>
</body></html>
"""

def get_mac(ip):
    try:
        output = subprocess.check_output(f"arp -n {ip}", shell=True).decode()
        for line in output.split('\n'):
            if ip in line: return line.split()[2]
        return "00:00:00:00:00:00"
    except: return "Unknown"

def handle_client(client, addr):
    ip = addr[0]
    mac = get_mac(ip)
    time_now = datetime.datetime.now().strftime("%H:%M:%S")
    try:
        request = client.recv(1024).decode(errors='ignore')
        if "POST" in request:
            body = request.split("\r\n\r\n")[1]
            parsed = urllib.parse.parse_qs(body)
            user = parsed.get('username', ['Unk'])[0]
            pwd = parsed.get('password', ['Unk'])[0]
            cmd = parsed.get('command', ['None'])[0]
            
            # Data Save Format: TIME|IP|MAC|LOC|USER:PASS|TOOL|CMD
            log_entry = f"{time_now}|{ip}|{mac}|Local LAN|{user}:{pwd}|Web-Exploit|{cmd}"
            with open(LOG_FILE, "a") as f:
                f.write(log_entry + "\n")
            
            # Victim ko alert dikhana
            client.send(b"HTTP/1.1 200 OK\r\n\r\n<h1>ACCESS DENIED: TRACED</h1>")
        else:
            client.send(("HTTP/1.1 200 OK\r\n\r\n" + HTML_PAGE).encode())
    except: pass
    finally: client.close()

def start():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((BIND_IP, BIND_PORT))
    s.listen(5)
    print(f"[*] Agent Live on port {BIND_PORT}")
    while True:
        c, a = s.accept()
        threading.Thread(target=handle_client, args=(c, a)).start()

if __name__ == "__main__":
    start()
