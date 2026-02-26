import datetime
import logging

# Configure the logger
logger = logging.getLogger(__name__)


def get_full_name(firstname,lastname):
    try:
        # if middle_name == "":
        #     middle_name = ""
        # if middle_name is None:
        #     middle_name = ""

        # if middle_name == "" or middle_name is None:
        #     fullname = firstname + " " + lastname
        # else:
        #     fullname = firstname + " " + middle_name + " " + lastname

        fullname = firstname + " " + lastname
        return fullname

    except Exception as e:
        logger.exception(e)
        fullname = ""
        return fullname