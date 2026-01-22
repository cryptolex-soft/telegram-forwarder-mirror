# Telegram Channel Mirror Bot

A Python bot that mirrors messages from multiple Telegram source channels to specific topics in a destination channel using the Telethon library.

## Features

- Monitor multiple source channels simultaneously
- Forward messages to specific topics in a destination channel
- Handle different message types:
  - Text messages
  - Media (photos and documents)
  - Web page previews
- Automatic fallback to message forwarding if sending fails
- Built-in utility to check channel and topic IDs

## Prerequisites

- Python 3.7+
- Telegram API credentials (API ID and API Hash)
- Access to the source and destination channels

## Installation

1. Clone the repository:
```sh
git clone <repository-url>
cd tg_mirror_python
```

2. Install required dependencies:
```sh
pip install telethon
```

3. Obtain Telegram API credentials:
   - Go to https://my.telegram.org
   - Log in with your phone number
   - Navigate to "API development tools"
   - Create a new application to get your `API_ID` and `API_HASH`

## Configuration

Create a `config.py` file in the project root with the following structure:

```python
API_ID = 'your_api_id'
API_HASH = 'your_api_hash'

# Map of source channel names to their IDs
SOURCE_CHANNELS = {
    'channel_name_1': -1001234567890,
    'channel_name_2': -1009876543210,
}

# Map of source channel IDs to destination topic IDs
DESTINATION_CHANNELS = {
    -1001234567890: 12345,  # topic ID for channel_1
    -1009876543210: 67890,  # topic ID for channel_2
}

# Destination channel ID (where messages will be mirrored)
DESTINATION_CHANNEL_ID = -1001111111111
```

## Usage

### Running the Bot

To start mirroring messages:

```sh
python main.py run
```

### Checking Channel and Topic IDs

To monitor a channel and identify topic IDs:

```sh
python main.py check_ids
```

This mode will print information about incoming messages, including their topic IDs, which you can use to configure the `DESTINATION_CHANNELS` mapping.

## How It Works

1. The bot connects to Telegram using your API credentials
2. It listens for new messages in the configured source channels
3. When a message arrives, it determines the corresponding topic ID from the mapping
4. The message is sent to the destination channel in the appropriate topic
5. Different message types are handled appropriately:
   - Web previews are sent as text without preview
   - Media messages preserve their media with captions
   - Text messages are sent directly

## File Structure

- `main.py` - Main bot logic and message handlers
- `config.py` - Configuration file (not tracked in git)
- `session_name.session` - Telethon session file (auto-generated)

## Logging

The bot uses Python's built-in logging module with INFO level. Logs include:
- Client startup confirmation
- Channel monitoring information
- Message processing details
- Error messages and fallback attempts

## Error Handling

The bot includes robust error handling:
- If sending a message fails, it attempts to forward the message instead
- All errors are logged with detailed information
- The bot continues running even if individual messages fail to process

## Security Notes

- Never commit your `config.py` file or session files to version control
- Keep your API credentials secure
- Configure `.gitignore` to exclude sensitive files
