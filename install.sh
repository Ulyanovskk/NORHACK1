#!/bin/bash

# NORHACK Installation Script for WSL2 (Ubuntu)
# -------------------------------------------

echo -e "\033[1;34m[*] Starting NORHACK installation...\033[0m"

# 1. Update and install basic dependencies
echo -e "\033[1;32m[+] Installing system dependencies...\033[0m"
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv nmap gobuster nikto sqlmap ffuf

# 2. Create virtual environment
echo -e "\033[1;32m[+] Setting up Python virtual environment...\033[0m"
python3 -m venv venv
source venv/bin/activate

# 3. Install Python requirements
echo -e "\033[1;32m[+] Installing Python packages...\033[0m"
pip install --upgrade pip
pip install -r requirements.txt

# 4. Setup .env if not exists
if [ ! -f .env ]; then
    echo -e "\033[1;32m[+] Creating .env from example...\033[0m"
    cp .env.example .env
    echo -e "\033[1;33m[!] IMPORTANT: Edit .env to add your API keys!\033[0m"
fi

# 5. Add alias to .bashrc or .zshrc
SHELL_CONFIG=""
if [ -f "$HOME/.bashrc" ]; then
    SHELL_CONFIG="$HOME/.bashrc"
elif [ -f "$HOME/.zshrc" ]; then
    SHELL_CONFIG="$HOME/.zshrc"
fi

if [ -n "$SHELL_CONFIG" ]; then
    if ! grep -q "alias hack=" "$SHELL_CONFIG"; then
        echo -e "\033[1;32m[+] Adding 'hack' alias to $SHELL_CONFIG...\033[0m"
        echo "alias hack='$(pwd)/venv/bin/python $(pwd)/hack.py'" >> "$SHELL_CONFIG"
        echo -e "\033[1;34m[*] Please run 'source $SHELL_CONFIG' to use the 'hack' command.\033[0m"
    fi
fi

# 6. Make hack.py executable
chmod +x hack.py

echo -e "\033[1;34m[*] NORHACK installation complete!\033[0m"
echo -e "\033[1;33m[*] Usage: hack nmap -sV <target> OR nmap -sV <target> | hack\033[0m"
