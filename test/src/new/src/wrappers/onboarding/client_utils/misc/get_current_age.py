from datetime import date, datetime


def get_current_age(date_of_birth):
    """
    The get_current_age function takes a date of birth as an argument and returns the current age in years.
        Args:
            date_of_birth (str): The date of birth to be used for calculating the current age.

    :param date_of_birth: Calculate the age of a person
    :return: The current age of the person
    """
    today_date = str(date.today())
    dt1 = datetime.strptime(date_of_birth, "%Y-%m-%d")
    dt2 = datetime.strptime(today_date, "%Y-%m-%d")
    rounded_dt1 = dt1.replace(hour=0, minute=0, second=0, microsecond=0)
    rounded_dt2 = dt2.replace(hour=0, minute=0, second=0, microsecond=0)
    delta = (rounded_dt2 - rounded_dt1)
    days = delta.days
    year = days // 365
    return year
