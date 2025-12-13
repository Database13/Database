import os
import asyncio
import logging
import urllib.parse
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.request import HTTPXRequest

# Token bot Telegram - GANTI DENGAN TOKEN ANDA
TOKEN = "8229131774:AAEHGATi0Zc3Ibf349lN6ShU4grh4X13rt4"

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /start"""
    chat_id = update.effective_chat.id
    
    # Kirim foto pertama
    photo_url = 'https://images.unsplash.com/photo-1611605698335-8b1569810432?w=500&auto=format&fit=crop&q=60'
    
    try:
        await update.message.reply_photo(
            photo=photo_url,
            caption="*SUPER BOT 40 FITUR MENANTIKAN MU!*",
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error sending photo: {e}")
    
    # Kirim pesan welcome
    welcome_text = """
─ Olaaa, I am a telegram bot created by @FikyzModsOfficial

⌜ Informasion Phantom-Md ⌟
⬡ Author: @FikyzModsOfficial 
⬡ Version: 1.0.0
⬡ Prefix: / 
⬡ Status: Vip

ALL FITUR FIXZCOREX MD
-/iqc
-/brat

*ingin membeli script bisa pv @FikyzModsOfficial ya!*
    """
    
    await update.message.reply_text(
        welcome_text,
        parse_mode='Markdown'
    )

async def iqc_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /iqc"""
    chat_id = update.effective_chat.id
    
    if not context.args:
        await update.message.reply_text('❌ Format salah! Gunakan: /iqc <text> | <chatTime> | <statusBarTime>')
        return
    
    # Gabungkan semua argumen
    full_text = ' '.join(context.args)
    
    # Parse argumen
    if '|' not in full_text:
        await update.message.reply_text('❌ Format salah! Gunakan: /iqc <text> | <chatTime> | <statusBarTime>')
        return
    
    parts = full_text.split('|')
    if len(parts) < 3:
        await update.message.reply_text('❌ Format salah! Gunakan: /iqc <text> | <chatTime> | <statusBarTime>')
        return
    
    text = parts[0].strip()
    chatTime = parts[1].strip()
    statusBarTime = parts[2].strip()
    
    try:
        # Kirim pesan sedang memproses
        processing_msg = await update.message.reply_text("🔄 Sedang membuat gambar...")
        
        # Buat URL API
        api_url = f"https://api.deline.web.id/maker/iqc?text={urllib.parse.quote(text)}&chatTime={urllib.parse.quote(chatTime)}&statusBarTime={urllib.parse.quote(statusBarTime)}"
        
        # Download gambar dari API
        response = requests.get(api_url, timeout=30)
        response.raise_for_status()
        
        # Cek jika response adalah gambar
        if 'image' in response.headers.get('content-type', ''):
            # Simpan sementara ke file
            temp_file = f"temp_iqc_{chat_id}.jpg"
            with open(temp_file, "wb") as f:
                f.write(response.content)
            
            # Kirim gambar
            with open(temp_file, "rb") as photo:
                await update.message.reply_photo(
                    photo=photo,
                    caption=f"✅ Gambar berhasil dibuat!\nTeks: {text}"
                )
            
            # Hapus file temporer
            os.remove(temp_file)
        else:
            await update.message.reply_text('❌ API tidak mengembalikan gambar yang valid')
        
        # Hapus pesan processing
        await context.bot.delete_message(chat_id=chat_id, message_id=processing_msg.message_id)
            
    except requests.exceptions.Timeout:
        await update.message.reply_text('❌ Timeout: Server tidak merespons dalam 30 detik')
    except requests.exceptions.RequestException as e:
        await update.message.reply_text(f'❌ Gagal menghubungi server API: {str(e)}')
    except Exception as e:
        await update.message.reply_text(f'❌ Gagal membuat gambar: {str(e)}')

async def brat_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /brat"""
    chat_id = update.effective_chat.id
    
    if not context.args:
        await update.message.reply_text('❌ Format salah! Gunakan: /brat <text>')
        return
    
    text = ' '.join(context.args)
    
    try:
        # Kirim pesan sedang memproses
        processing_msg = await update.message.reply_text("🔄 Sedang memproses teks...")
        
        # Kirim request ke API
        api_url = f"https://api.deline.web.id/maker/brat?text={urllib.parse.quote(text)}"
        
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if data and data.get('status') == True and data.get('result'):
            result_text = data['result']
            await update.message.reply_text(result_text)
        else:
            await update.message.reply_text('❌ Gagal memproses teks: Response tidak valid dari API')
        
        # Hapus pesan processing
        await context.bot.delete_message(chat_id=chat_id, message_id=processing_msg.message_id)
                
    except requests.exceptions.Timeout:
        await update.message.reply_text('❌ Timeout: Server tidak merespons dalam 10 detik')
    except requests.exceptions.RequestException as e:
        await update.message.reply_text(f'❌ Gagal menghubungi server API: {str(e)}')
    except Exception as e:
        await update.message.reply_text(f'❌ Gagal memproses teks: {str(e)}')

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk error"""
    logger.error(f"Update {update} caused error {context.error}")
    
    if update and update.effective_chat:
        try:
            await update.effective_chat.send_message(
                "❌ Terjadi kesalahan saat memproses perintah Anda. Silakan coba lagi."
            )
        except:
            pass

def main():
    """Fungsi utama untuk menjalankan bot"""
    # Konfigurasi request
    request = HTTPXRequest(
        connection_pool_size=50,
        read_timeout=30,
        write_timeout=30,
        connect_timeout=30,
        pool_timeout=30
    )
    
    # Buat aplikasi dengan konfigurasi request
    application = Application.builder().token(TOKEN).request(request).build()
    
    # Tambahkan handler
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("iqc", iqc_command))
    application.add_handler(CommandHandler("brat", brat_command))
    
    # Tambahkan error handler
    application.add_error_handler(error_handler)
    
    # Jalankan bot
    print("=" * 50)
    print("🤖 BOT TELEGRAM SEDANG DIAKTIFKAN")
    print("=" * 50)
    print(f"Author: @FikyzModsOfficial")
    print(f"Versi: 1.0.0")
    print(f"Prefix: /")
    print("=" * 50)
    print("📱 Status: ONLINE")
    print("⚠️  Tekan Ctrl+C untuk menghentikan bot")
    print("=" * 50)
    
    # Jalankan polling
    application.run_polling(
        poll_interval=1,
        timeout=30,
        drop_pending_updates=True,
        allowed_updates=Update.ALL_TYPES
    )

if __name__ == '__main__':
    print("\n" + "="*50)
    print("📋 PANDUAN INSTALASI TERMUX")
    print("="*50)
    print("\n🔧 LANGKAH 1: Update package")
    print("   pkg update && pkg upgrade -y")
    
    print("\n🔧 LANGKAH 2: Install Python")
    print("   pkg install python -y")
    
    print("\n🔧 LANGKAH 3: Install package required")
    print("   pip install python-telegram-bot requests")
    
    print("\n🔧 LANGKAH 4: Buat file bot.py")
    print("   nano bot.py")
    print("   (Copy paste kode ini, Ctrl+X, Y, Enter)")
    
    print("\n🔧 LANGKAH 5: Edit TOKEN bot")
    print("   Ganti 'MASUKKAN_TOKEN_BOT_ANDA_DISINI'")
    print("   dengan token bot Anda dari @BotFather")
    
    print("\n🔧 LANGKAH 6: Jalankan bot")
    print("   python bot.py")
    
    print("\n" + "="*50)
    print("🎯 CARA DAPATKAN TOKEN BOT:")
    print("="*50)
    print("1. Buka Telegram, cari @BotFather")
    print("2. Ketik /newbot")
    print("3. Ikuti petunjuk (beri nama dan username)")
    print("4. Salin token (format: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz)")
    
    print("\n" + "="*50)
    print("⚠️  PERHATIAN:")
    print("="*50)
    print("1. Token bersifat RAHASIA, jangan bagikan!")
    print("2. Pastikan Termux memiliki koneksi internet")
    print("3. Bot harus di-start di chat Telegram")
    print("="*50 + "\n")
    
    # Cek apakah TOKEN sudah diganti
    if TOKEN == "MASUKKAN_TOKEN_BOT_ANDA_DISINI":
        print("❌ ERROR: Token belum diganti!")
        print("Silakan edit file bot.py dan ganti TOKEN")
    else:
        print("✅ Token sudah diatur, menjalankan bot...")
        try:
            main()
        except KeyboardInterrupt:
            print("\n\n👋 Bot dihentikan oleh pengguna")
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Coba periksa token atau koneksi internet")