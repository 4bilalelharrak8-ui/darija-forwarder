import asyncio
import os
from telethon import TelegramClient, events

api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')
source_channel = os.getenv('SOURCE_CHANNEL', 'hiaimediaen')
target_channel = int(os.getenv('TARGET_CHANNEL'))

client = TelegramClient('session', api_id, api_hash)

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    try:
        await client.forward_messages(target_channel, event.message)
        print(f"Forwarded: {source_channel} → {target_channel}")
    except Exception as e:
        print(f"Error: {e}")

async def main():
    await client.start()
    print(f"Bot started. Monitoring {source_channel}...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
