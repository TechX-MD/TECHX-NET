#!/data/data/com.termux/files/usr/bin/bash

echo "=============================="
echo "     TECHX-NET v2.0 SETUP"
echo "=============================="

echo "[+] Checking Python..."

if ! command -v python >/dev/null 2>&1
then
    echo "Python not found"
    exit 1
fi


echo "[+] Creating folders..."

mkdir -p core config plugins logs exports cache assets


echo "[+] Installing dependencies..."

python -m pip install -r requirements.txt


echo "[+] Setup complete!"

echo "Run:"
echo "python main.py"
