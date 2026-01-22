from telethon import TelegramClient, events
import asyncio
import logging
from telethon.tl.types import MessageMediaWebPage, MessageMediaPhoto, MessageMediaDocument
import sys
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

api_id = int(config.API_ID)
api_hash = config.API_HASH

source_channels = config.SOURCE_CHANNELS
destination_channels = config.DESTINATION_CHANNELS
destination_channel_id = config.DESTINATION_CHANNEL_ID

client = TelegramClient('session_name', api_id, api_hash)

async def main():
    await client.start()
    logger.info("Client started")
    
    try:
        destination_channel = await client.get_entity(destination_channel_id)
        logger.info(f"Destination channel: {destination_channel.title} (ID: {destination_channel_id})")
        
        source_channel_ids = list(source_channels.values())
        logger.info(f"Monitoring {len(source_channel_ids)} source channels")
        
        @client.on(events.NewMessage(chats=source_channel_ids))
        async def message_handler(event):
            message = event.message
            source_channel_id = event.chat_id
            
            # Locate the topic ID for the source channel
            if source_channel_id not in destination_channels:
                logger.warning(f"No topic mapping found for channel {source_channel_id}")
                return
            
            topic_id = destination_channels[source_channel_id]
            logger.info(f"Processing message from channel {source_channel_id} to topic {topic_id}")
            
            try:
                if isinstance(message.media, MessageMediaWebPage):
                    # For web preview, send only text without preview
                    await client.send_message(
                        destination_channel_id,
                        message.text or message.message or "",
                        reply_to=topic_id,
                        link_preview=False
                    )
                    logger.info(f"Web preview message sent to topic {topic_id}")
                    
                elif isinstance(message.media, (MessageMediaPhoto, MessageMediaDocument)):
                    # media message
                    await client.send_file(
                        destination_channel_id,
                        message.media,
                        caption=message.text or message.message or "",
                        reply_to=topic_id
                    )
                    logger.info(f"Media message sent to topic {topic_id}")
                    
                elif message.text or message.message:
                    # Default message
                    await client.send_message(
                        destination_channel_id,
                        message.text or message.message,
                        reply_to=topic_id,
                        link_preview=False
                    )
                    logger.info(f"Text message sent to topic {topic_id}")
                    
                else:
                    logger.warning(f"Unknown message type, attempting forward")
                    await message.forward_to(destination_channel_id)
                
            except Exception as e:
                logger.error(f"Error forwarding message: {e}")
                try:
                    await message.forward_to(destination_channel_id)
                    logger.info(f"Message forwarded using alternative method")
                except Exception as e2:
                    logger.error(f"Alternative forward failed: {e2}")
        
        logger.info("Bot is running. Listening for messages...")
        await client.run_until_disconnected()
        
    except Exception as e:
        logger.error(f"Error in main: {e}")
        raise

async def get_channel_ids():
    await client.start()
    
    try:
        channel = await client.get_entity(destination_channel_id)
        logger.info(f"Monitoring channel: {channel.title} (ID: {destination_channel_id})")
        
        @client.on(events.NewMessage(chats=destination_channel_id))
        async def topic_handler(event):
            message = event.message
            
            if message.reply_to and message.reply_to.reply_to_top_id:
                topic_id = message.reply_to.reply_to_top_id
                print(f"Message ID: {message.id}, Topic ID: {topic_id}, Text: {message.text[:50] if message.text else 'Media'}")
            elif message.reply_to and message.reply_to.reply_to_msg_id:
                topic_id = message.reply_to.reply_to_msg_id
                print(f"Message ID: {message.id}, Topic ID: {topic_id}, Text: {message.text[:50] if message.text else 'Media'}")
            else:
                print(f"Message ID: {message.id}, No topic (General), Text: {message.text[:50] if message.text else 'Media'}")
        
        logger.info("Listening for messages in topics...")
        await client.run_until_disconnected()
        
    except Exception as e:
        logger.error(f"Error: {e}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python main.py [run|check_ids]")
        sys.exit(1)

    mode = sys.argv[1].lower()
    if mode == 'run':
        asyncio.run(main())
    elif mode == 'check_ids':
        asyncio.run(get_channel_ids())
    else:
        print(f"Unknown mode: {mode}")
        print("Usage: python main.py [run|check_ids]")