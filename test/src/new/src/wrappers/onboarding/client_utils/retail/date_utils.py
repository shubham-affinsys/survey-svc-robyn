from datetime import datetime


def convert_date_to_yyyy_mm_dd(input_date):
    if input_date is None:
        return ""
    try:
        # Attempt to parse as datetime with timezone
        date_obj = datetime.strptime(input_date, '%Y-%m-%dT%H:%M:%S%z')

    except ValueError:
        try:
            # Attempt to parse as date without timezone
            date_obj = datetime.strptime(input_date, '%Y-%m-%d')

        except ValueError:
            # If unable to parse, return None
            return None

    # Convert to the desired format
    formatted_date = date_obj.strftime('%Y-%m-%d')
    return formatted_date


def convert_date_to_dd_mm_yyyy(input_date):
    if input_date is None:
        return ""
    try:
        # Attempt to parse as datetime with timezone
        date_obj = datetime.strptime(input_date, '%Y-%m-%dT%H:%M:%S%z')

    except ValueError:
        try:
            # Attempt to parse as date without timezone
            date_obj = datetime.strptime(input_date, '%Y-%m-%d')

        except ValueError:
            # If unable to parse, return None
            return None

    # Convert to the desired format
    formatted_date = date_obj.strftime('%d-%m-%Y')
    return formatted_date


def convert_date_to_yyyy_mm_dd_t_00(input_date):
    if input_date is None:
        return ""
    try:
        # Attempt to parse as datetime with timezone
        date_obj = datetime.strptime(input_date, '%Y-%m-%dT%H:%M:%S%z')

    except ValueError:
        try:
            # Attempt to parse as date without timezone
            date_obj = datetime.strptime(input_date, '%Y-%m-%d')

        except ValueError:
            # If unable to parse, return None
            return None

    # Convert to the desired format
    formatted_date = str(date_obj.strftime('%Y-%m-%d')) + "T00:00:00.000T0"
    return formatted_date
