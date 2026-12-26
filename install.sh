#!/data/data/com.termux/files/usr/bin/bash
# SAIFIX Metadata Remover Bot — Auto Installer

echo "🚀 SAIFIX Metadata Bot install ho raha hai..."

# 1. System packages (Termux)
pkg update -y && pkg upgrade -y
pkg install python -y
pkg install exiftool -y   # agar metadata ke liye chahiye

# 2. Python packages
pip install --upgrade pip
pip install -r requirements.txt

# 3. .env file check
if [ ! -f .env ]; then
    echo "⚠️  .env file nahi mili!"
    echo "BOT_TOKEN=your_token_here" > .env
    echo "✅ .env file bana di gayi hai. Ab usme apna token daalo:"
    echo "   nano .env"
else
    echo "✅ .env file pehle se maujood hai"
fi

echo "🎉 Install complete! Ab bot chalane ke liye:"
echo "   python metadata.py"
