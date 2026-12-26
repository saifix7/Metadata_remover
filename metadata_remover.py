import telebot
from PIL import Image
import os
import io
from dotenv import load_dotenv

# ═══════════════════════════════════════════════════════════
# Token .env file se load hoga
# ═══════════════════════════════════════════════════════════
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    print("❌ Error: BOT_TOKEN .env file mein nahi mila!")
    print("   .env file banao aur usme BOT_TOKEN=your_token likho")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = (
        "👋 <b>Welcome to SAIFIX Metadata Remover Bot!</b>\n\n"
        "Mujhe koi bhi photo bhejo, aur main usme se saara chhipa hua data "
        "(AI Tag, Location, Camera Info) delete karke aapko ekdum saaf photo wapas dunga.\n\n"
        "🔒 Aapki privacy meri priority hai."
    )
    bot.reply_to(message, text, parse_mode="HTML")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    msg = bot.reply_to(message, "⏳ Photo process ho rahi hai... Please wait.")
    
    try:
        # 1. Sabse badi quality wali photo download karo
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        
        # 2. Image open karo
        image = Image.open(io.BytesIO(downloaded_file))
        
        # 3. Data nikaalo (bina metadata ke)
        data = list(image.getdata())
        image_without_exif = Image.new(image.mode, image.size)
        image_without_exif.putdata(data)
        
        # 4. Nayi clean image save karo memory mein
        output = io.BytesIO()
        image_without_exif.save(output, format='JPEG')
        output.seek(0)
        
        # 5. Wapas user ko bhejo
        bot.edit_message_text("✅ Metadata clean ho gaya! Nayi photo bhej raha hoon.", message.chat.id, msg.message_id)
        bot.send_photo(message.chat.id, output, caption="✨ <b>Yeh rahi aapki saaf photo!</b>\nAb isme koi location ya AI tag nahi hai.", parse_mode="HTML")
        
    except Exception as e:
        bot.edit_message_text(f"❌ Error aaya: {str(e)}", message.chat.id, msg.message_id)

@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.reply_to(message, "Mujhe photo bhejo (as a normal photo or file), main uska data delete kar dunga!")

if __name__ == '__main__':
    print("🤖 SAIFIX Metadata Bot chalu ho gaya...")
    bot.polling(none_stop=True)
