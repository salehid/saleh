from telethon import TelegramClient, events
from googletrans import Translator
import re
# === CONFIG ===
api_id = 25345192      # replace with your api_id
api_hash = "c42c84c808b4d5fccdb080cf106f9a19"  # replace with your api_hash
source_channel = -1002354707631   # channel username or ID
target_channel = "PowerByForex"   # your channel username or ID

client = TelegramClient("forwarder", api_id, api_hash)
translator = Translator()

# Adjust prices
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

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    text = event.raw_text
    media = event.media

    final_text = None
    if text:
        adjusted = adjust_prices(text)
        final_text = translator.translate(adjusted, dest="ar").text

    await client.send_message(
        target_channel,
        final_text if final_text else "",
        file=media
    )

print("🚀 Bot is running...")
client.start()
client.run_until_disconnected()
