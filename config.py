API_ID = "API_ID" #YOUR API ID (get it from my.telegram.org)
API_HASH = "API_HASH" # YOUR API HASH (get it from my.telegram.org)

SOURCE_CHANNEL = -1001111111111 #CHANNEL ID FROM WHICH WE WANT TO FORWARD MESSAGES

DESTINATION_CHANNEL_ID = -1001111111111 #OUR CHANNEL ID

DESTINATION_CHANNELS = {
    -1001111111111: 1, #channel_id: topic_id (sending msg from channel id to our channel topic id)
}