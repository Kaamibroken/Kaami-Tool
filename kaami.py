import os
import json
import time
import requests
from colorama import Fore, Style, init

init(autoreset=True)

VPS_FILE = "vps_list.json"
# Yahan apni SIM Info API ka URL set karein
SIM_API_URL = "https://wasifali.biz.id/public_apis/sim-info-api.php?search="

TELEGRAM_CHANNEL = "https://t.me/Kami_Broken5"
TELEGRAM_ID = "https://t.me/Kaami_Broken"
WHATSAPP_CHANNEL = "https://whatsapp.com/channel/0029VbC7FKh1iUxTMBdLXb2L"

def clear_screen():
    os.system('clear')

def print_gradient(text):
    lines = text.strip('\n').split('\n')
    max_len = max(len(line) for line in lines)
    start_rgb = (255, 130, 0)
    end_rgb = (220, 30, 220)

    for line in lines:
        out = ""
        for i, char in enumerate(line):
            if char == " ":
                out += " "
            else:
                ratio = i / max(1, max_len - 1)
                r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * ratio)
                g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * ratio)
                b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * ratio)
                out += f"\033[1;38;2;{r};{g};{b}m{char}"
        print(out + "\033[0m")

def banner():
    clear_screen()
    ascii_art = """
 _  __     _        _     __  __  ___ 
| |/ /    / \\      / \\   |  \\/  ||_ _|
| ' /    / _ \\    / _ \\  | |\\/| | | | 
| . \\   / ___ \\  / ___ \\ | |  | | | | 
|_|\\_\\ /_/   \\_\\/_/   \\_\\|_|  |_||___|
"""
    print_gradient(ascii_art)
    print(f"\033[38;2;255;100;50m{'─' * 52}\033[0m")
    print(f" 💔 \033[1;38;2;50;255;150mKAAMI ZONE\033[0m  |  \033[1;36mDev: @Kaami_Broken\033[0m")
    print(f" 📢 \033[1;33mTG Channel:\033[0m {TELEGRAM_CHANNEL}")
    print(f" 💬 \033[1;32mWA Channel:\033[0m {WHATSAPP_CHANNEL}")
    print(f"\033[38;2;255;100;50m{'─' * 52}\033[0m")
    print(f" \033[1;31m[!] \033[1;33mROOT ACCESS  \033[1;31m// \033[1;36mNO MERCY  \033[1;31m// \033[1;32mDARK MODE\033[0m\n")

def sim_database():
    while True:
        banner()
        print(Fore.CYAN + "=== SIM DATABASE LOOKUP SYSTEM ===\n")
        query = input(Fore.YELLOW + "[+] Number (03xxxxxxxxx) ya CNIC enter karein (0 for Back): ").strip()

        if query == '0':
            break
        if not query:
            continue

        if query.startswith("+92"):
            query = "0" + query[3:]
        elif query.startswith("92") and len(query) == 12:
            query = "0" + query[2:]

        print(Fore.CYAN + "\n[*] Database mein search ho raha hai...\n")
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(f"{SIM_API_URL}{query}", headers=headers, timeout=15)
            
            try:
                data = response.json()
            except Exception:
                print(Fore.RED + "[!] API ne valid JSON return nahi kiya. Raw response:")
                print(Fore.WHITE + response.text[:300])
                input(Fore.YELLOW + "\nEnter dabayein...")
                continue

            records = []
            if isinstance(data, list):
                records = data
            elif isinstance(data, dict):
                if "data" in data and isinstance(data["data"], list):
                    records = data["data"]
                elif "records" in data and isinstance(data["records"], list):
                    records = data["records"]
                elif "result" in data and isinstance(data["result"], list):
                    records = data["result"]
                elif any(k in data for k in ["name", "Name", "number", "Number", "cnic", "CNIC"]):
                    records = [data]

            if records:
                print(Fore.GREEN + f"[✔] Total Records Found: {len(records)}\n")
                for idx, rec in enumerate(records, 1):
                    print(Fore.MAGENTA + f"┌─── Record #{idx} ───────────────────────────")
                    for key, val in rec.items():
                        if val and str(val).strip().lower() not in ["null", "none", ""]:
                            print(Fore.YELLOW + f"│ {key.upper():<10} : " + Fore.WHITE + f"{val}")
                    print(Fore.MAGENTA + "└──────────────────────────────────────────\n")
            else:
                print(Fore.RED + "[!] Is Number ya CNIC ka koi record nahi mila!")

        except requests.exceptions.Timeout:
            print(Fore.RED + "[!] Server Timeout! API slow hai ya down hai.")
        except Exception as e:
            print(Fore.RED + f"[!] Connection Error: {e}")

        input(Fore.CYAN + "Nayi search ke liye Enter dabayein...")

def load_vps():
    if os.path.exists(VPS_FILE):
        with open(VPS_FILE, "r") as f:
            return json.load(f)
    return []

def save_vps(data):
    with open(VPS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def vps_manager():
    while True:
        banner()
        print(Fore.CYAN + "=== VPS SSH MANAGER ===\n")
        print(Fore.GREEN + " [1] " + Fore.WHITE + "Connect Saved VPS")
        print(Fore.GREEN + " [2] " + Fore.WHITE + "Add New VPS")
        print(Fore.GREEN + " [3] " + Fore.WHITE + "Quick Connect (Direct IP)")
        print(Fore.RED + " [0] " + Fore.WHITE + "Back to Main Menu\n")

        choice = input("\033[1;31m┌─[\033[1;37mKaami VPS 💔\033[1;31m]─[\033[1;33m~\033[1;31m]\n└──╼ \033[1;36m# \033[0m")

        if choice == '1':
            vps_list = load_vps()
            if not vps_list:
                print(Fore.RED + "\n[!] Koi VPS save nahi hai! Pehle [2] se add karein.")
                time.sleep(2)
                continue
            print(Fore.YELLOW + "\nSaved Servers:")
            for idx, v in enumerate(vps_list, 1):
                print(Fore.GREEN + f" [{idx}] " + Fore.WHITE + f"{v['name']} ({v['user']}@{v['ip']}:{v['port']})")
            
            sel = input(Fore.YELLOW + "\nServer number select karein: ")
            if sel.isdigit() and 1 <= int(sel) <= len(vps_list):
                target = vps_list[int(sel) - 1]
                print(Fore.CYAN + f"\n[*] {target['name']} se connect ho raha hai...\n")
                os.system(f"ssh -p {target['port']} {target['user']}@{target['ip']}")
                input(Fore.WHITE + "\nSession khatam. Enter dabayein...")
            else:
                print(Fore.RED + "[!] Galat selection!")
                time.sleep(1)

        elif choice == '2':
            name = input(Fore.YELLOW + "\n[+] VPS ka naam rakhein (e.g. My-Ubuntu): ")
            ip = input(Fore.YELLOW + "[+] VPS IP Address: ")
            user = input(Fore.YELLOW + "[+] Username (default root): ") or "root"
            port = input(Fore.YELLOW + "[+] SSH Port (default 22): ") or "22"

            vps_list = load_vps()
            vps_list.append({"name": name, "ip": ip, "user": user, "port": port})
            save_vps(vps_list)
            print(Fore.GREEN + "\n[✔] VPS save ho gaya!")
            time.sleep(1.5)

        elif choice == '3':
            ip = input(Fore.YELLOW + "\n[+] VPS IP Address: ")
            user = input(Fore.YELLOW + "[+] Username (default root): ") or "root"
            port = input(Fore.YELLOW + "[+] Port (default 22): ") or "22"
            print(Fore.CYAN + f"\n[*] Connecting to {user}@{ip}...\n")
            os.system(f"ssh -p {port} {user}@{ip}")
            input(Fore.WHITE + "\nSession khatam. Enter dabayein...")

        elif choice == '0':
            break

def ip_lookup():
    ip = input(Fore.YELLOW + "\n[+] IP Address enter karein: ")
    print(Fore.CYAN + "[*] Data fetch ho raha hai...\n")
    time.sleep(1)
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}").json()
        if res['status'] == 'success':
            print(Fore.GREEN + f"Country : {res['country']}")
            print(Fore.GREEN + f"City    : {res['city']}")
            print(Fore.GREEN + f"ISP     : {res['isp']}")
        else:
            print(Fore.RED + "[!] Invalid IP Address!")
    except Exception as e:
        print(Fore.RED + f"[!] Error: {e}")
    input(Fore.WHITE + "\nWapas menu mein jane ke liye Enter dabayein...")

def official_links():
    while True:
        banner()
        print(Fore.CYAN + "=== KAAMI 💔 OFFICIAL LINKS ===\n")
        print(Fore.GREEN + " [1] " + Fore.WHITE + f"Telegram Official Channel ({TELEGRAM_CHANNEL})")
        print(Fore.GREEN + " [2] " + Fore.WHITE + f"Telegram Official ID      ({TELEGRAM_ID})")
        print(Fore.GREEN + " [3] " + Fore.WHITE + f"WhatsApp Official Channel ({WHATSAPP_CHANNEL})")
        print(Fore.RED + " [0] " + Fore.WHITE + "Back to Main Menu\n")

        choice = input("\033[1;31m┌─[\033[1;37mKaami Links 💔\033[1;31m]─[\033[1;33m~\033[1;31m]\n└──╼ \033[1;36m# \033[0m")
        if choice == '1':
            os.system(f"termux-open-url {TELEGRAM_CHANNEL}")
        elif choice == '2':
            os.system(f"termux-open-url {TELEGRAM_ID}")
        elif choice == '3':
            os.system(f"termux-open-url {WHATSAPP_CHANNEL}")
        elif choice == '0':
            break
        else:
            print(Fore.RED + "\n[!] Galat option!")
            time.sleep(1)

def main_menu():
    while True:
        banner()
        print(Fore.GREEN + " [1] " + Fore.WHITE + "SIM Database Lookup (Number / CNIC)")
        print(Fore.GREEN + " [2] " + Fore.WHITE + "VPS SSH Manager (Connect / Save)")
        print(Fore.GREEN + " [3] " + Fore.WHITE + "IP Address Tracker")
        print(Fore.GREEN + " [4] " + Fore.WHITE + "Official Channels & Contact (KAAMI 💔)")
        print(Fore.RED + " [0] " + Fore.WHITE + "Exit\n")

        choice = input("\033[1;31m┌─[\033[1;37mKaami 💔\033[1;31m]─[\033[1;33m~\033[1;31m]\n└──╼ \033[1;36m# \033[0m")

        if choice == '1':
            sim_database()
        elif choice == '2':
            vps_manager()
        elif choice == '3':
            ip_lookup()
        elif choice == '4':
            official_links()
        elif choice == '0':
            print(Fore.RED + "\nAllah Hafiz! — KAAMI 💔")
            break
        else:
            print(Fore.RED + "\n[!] Galat option select kiya hai!")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
