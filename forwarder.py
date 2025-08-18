import os
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator

# Load secrets from environment variables
api_id = int(os.environ.get("API_ID"))
api_hash = os.environ.get("API_HASH")
source_channel = os.environ.get("SOURCE_CHANNEL")
target_channel = os.environ.get("TARGET_CHANNEL")

# Session name (do not include secrets in GitHub)
session_path = "forwarder.session"

# Create Telegram client
client = TelegramClient(session_path, api_id, api_hash)

# Start the client
@client.on(events.NewMessage(chats=source_channel))
async def forward_message(event):
    # Get original message text
    message_text = event.message.message
    
    # Translate message (optional)
    translated_text = GoogleTranslator(source='auto', target='ar').translate(message_text)
    
    # Forward to target channel
    await client.send_message(target_channel, translated_text)

# Run the client
client.start()
client.run_until_disconnected()

