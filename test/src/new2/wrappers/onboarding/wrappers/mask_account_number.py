import logging
from ...config.journey_config import MASK_CHARACTER

logger = logging.getLogger(__name__)


def mask_account_number(account_number):
    account_number = str(account_number)
    mask_character = MASK_CHARACTER
    try:
        if account_number != "" and len(account_number) > 7:
            starting_letters = account_number[:2]
            ending_letters = account_number[-4:]
            total_length = len(account_number)
            left_masked = ending_letters.rjust(total_length, mask_character)[2:]
            final = starting_letters + left_masked
            return final
        else:
            final = account_number[-2:].rjust(len(account_number), mask_character)
            return final
    except Exception as e:
        logger.info(f"Exception Found : {e}")
        final = account_number[-2:].rjust(len(account_number), mask_character)
        return final

