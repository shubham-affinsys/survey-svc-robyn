from datetime import datetime
from ...external_api.config.core_config import TIME_STAMP
import pytz
def get_day_suffix(day):
        if 4 <= day <= 20 or 24 <= day <= 30:
            return "th"
        else:
            return ["st", "nd", "rd"][day % 10 - 1]
        
def format_custom_date():
    now = datetime.now(pytz.timezone(TIME_STAMP))
    day = now.day
    suffix = get_day_suffix(day)
    formatted_date = now.strftime(f"%#d{suffix} %B %Y")
    return formatted_date
