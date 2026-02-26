import datetime
import base64
import logging
import pytz  # Add pytz for time zone handling

# Configure the logger
logger = logging.getLogger(__name__)

from ..config.journey_config import (
    CHANNEL_ID,
    PASSKEY
)
# CHANNEL_ID = "871269"
# PASSKEY = "Dw9j+NxvPeg"

def password_generator(timezone_str="UTC"):
    # Get the specified time zone
    try:
        timezone = pytz.timezone("UTC")
        # print(f"Timezone: {timezone}")
    except pytz.UnknownTimeZoneError:
        logger.error(f"Unknown timezone: {timezone_str}, defaulting to UTC")
        timezone = pytz.utc

    # Get current time in the specified time zone in the format YYYYMMDDHHmmss
    timestamp = datetime.datetime.now(timezone).strftime('%Y%m%d%H%M%S')
    # print(f"Timestamp: {timestamp}")

    # Log the variables
    # print(f"ChannelId: {CHANNEL_ID}")
    # print(f"PassKey: {PASSKEY}")

    # Create the string to encode
    string_to_encode = f"{CHANNEL_ID}{PASSKEY}{timestamp}"
    # print(f"String to encode: {string_to_encode}")

    # Encode the string in Base64
    base64_password = base64.b64encode(string_to_encode.encode()).decode('utf-8')

    # Log the encoded password
    # print(f"Encoded Password (Base64): {base64_password}")
    
    return base64_password, timestamp

# Test the function
password_generator("US/Pacific")