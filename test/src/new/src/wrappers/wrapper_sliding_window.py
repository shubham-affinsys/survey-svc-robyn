from core.utils import validators, wrappers

# from ..utils.params_config import MAX_RETRIES_LIMIT
import logging
import math
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
WINDOW_SIZE = 5


# wrappers.BaseWrapper
class WrapperSlidingWindow(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        logger.debug("Sliding window wrapper triggered...")
        # user_input = self.value
        slot_sliding_window_list = self.slots.get("slot_display_label_list")
        slot_counter_sw = int(self.slots.get("slot_counter_sw", 0))
        if slot_counter_sw < 0:
            slot_counter_sw = 0
        slot_upper_limit = math.ceil(len(slot_sliding_window_list) / WINDOW_SIZE) - 1
        if slot_counter_sw >= slot_upper_limit:
            slot_counter_sw = slot_upper_limit
        logger.info(f"slot_counter_sw ---> {slot_counter_sw}")
        slot_abort = "no"
        slot_display_label_list_sw = []
        slot_window_needed = "no"
        if WINDOW_SIZE >= len(slot_sliding_window_list):
            logger.info("Sliding window not needed as labels are less than 6")
            slot_window_needed = "no"
            slot_display_label_list_sw = slot_sliding_window_list
        else:
            logger.info("Sliding window needed as labels are more than 5")
            slot_window_needed = "yes"
            if (slot_counter_sw + 1) * WINDOW_SIZE <= len(slot_sliding_window_list):
                logger.info("The list can contain equal amount of labels")
                slot_display_label_list_sw = slot_sliding_window_list[
                    slot_counter_sw * WINDOW_SIZE : (slot_counter_sw + 1) * WINDOW_SIZE
                ]
                logger.info(slot_display_label_list_sw)
            else:
                logger.info("The list can contain equal amount of accounts")
                slot_display_label_list_sw = slot_sliding_window_list[
                    slot_counter_sw * WINDOW_SIZE :
                ]
            logger.info(slot_display_label_list_sw)
        next_node = {
            "title": "Next",
            "type": "payload",
            "desc": "next",
            "payload": "Next",
        }
        prev_node = {
            "title": "Previous",
            "type": "payload",
            "desc": "prev",
            "payload": "Previous",
        }
        if slot_window_needed == "yes":
            if slot_counter_sw == 0:
                slot_display_label_list_sw.append(next_node)
                logger.info(slot_display_label_list_sw)
            elif (
                slot_counter_sw
                == math.ceil(len(slot_sliding_window_list) / WINDOW_SIZE) - 1
            ):
                slot_display_label_list_sw.insert(
                    0,
                    prev_node,
                )
            else:
                slot_display_label_list_sw.insert(
                    0,
                    prev_node,
                )
                slot_display_label_list_sw.append(next_node)
        logger.info(slot_display_label_list_sw)
        self.slots["slot_abort"] = slot_abort
        self.slots["slot_counter_sw"] = slot_counter_sw
        self.slots["slot_display_label_list_sw"] = slot_display_label_list_sw
        self.slots["slot_display_label_list"] = slot_sliding_window_list
        self.slots["slot_upper_limit"] = slot_upper_limit