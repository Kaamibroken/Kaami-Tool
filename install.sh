#!/bin/bash
clear
echo -e "\e[1;33m[*] Installing KAAMI 💔 Tool Dependencies...\e[0m"
pkg update -y && pkg upgrade -y
pkg install python git openssh -y
pip install -r requirements.txt
chmod +x kaami.py
echo -e "\n\e[1;32m[✔] Installation Complete! Run tool using: python kaami.py\e[0m"
