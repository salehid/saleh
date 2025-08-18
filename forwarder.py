import os
import asyncio
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator

# -----------------------------
# Environment Variables
# -----------------------------
api_id = int(os.getenv("API_ID"))            # Your Telegram API ID
api_hash = os.getenv("API_HASH")             # Your Telegram API Hash
string_session = os.getenv("STRING_SESSION") # Your Telegram String Session

source_channel = os.getenv("SOURCE_CHANNEL") # e.g., "@sourcechannel"
target_channel = os.getenv("TARGET_CHANNEL") # e.g., "@targetchannel"

# -----------------------------
# Initialize Telegram Client
# -----------------------------
client = TelegramClient(
    session=string_session,
    api_id=api_id,
    api_hash=api_hash
)

# -----------------------------
# Translate & Forward Function
# -----------------------------
@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    try:
        original_text = event.message.message
        # Translate to English (change target language if needed)
        translated_text = GoogleTranslator(source='auto', target='en').translate(original_text)
        await client.send_message(target_channel, translated_text)
        print(f"Forwarded message: {translated_text}")
    except Exception as e:
        print(f"Error: {e}")

# -----------------------------
# Run the client
# -----------------------------
async def main():
    print("Bot is running...")
    await client.start()
    # Keep the client running
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
