import os
import re
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator

# === CONFIG from Environment Variables ===
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
source_channel = int(os.getenv("SOURCE_CHANNEL"))  # Channel ID
target_channel = os.getenv("TARGET_CHANNEL")        # Channel username

# Initialize Telethon client using session file
client = TelegramClient("forwarder", api_id, api_hash)

# Adjust prices function
def adjust_prices(text):
    if not text:
        return text
    patterns = {
        "US100": -20,
        "US30": -13,
        "US500": -7,
        "XAUUSD": 0
    }
    for asset, delta in patterns.items():
        matches = re.finditer(rf"({asset}\s+)(\d+(\.\d+)?)", text)
        for m in matches:
            old_price = float(m.group(2))
            new_price = old_price + delta
            text = text.replace(m.group(0), f"{asset} {new_price}")
    return text

# Event handler for new messages
@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    text = event.raw_text
    media = event.media

    final_text = None
    if text:
        adjusted = adjust_prices(text)
        # Translate to Arabic using deep-translator
        final_text = GoogleTranslator(source='auto', target='ar').translate(adjusted)

    await client.send_message(
        target_channel,
        final_text if final_text else "",
        file=media
    )

# Start the client
print("🚀 Bot is running...")
client.start()
client.run_until_disconnected()
