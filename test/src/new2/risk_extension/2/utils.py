from rest_framework.views import exception_handler


def remove_items(arr, item):
    """
    This function is to remove redundant element from a list
    :param arr:
    :param item:
    :return:list
    """
    res = []
    for i in arr:
        if i != item:
            res.append(i)
    return res


def check_for_duplicates(arr):
    """
   Check if given list contains any duplicates
   :param arr:
   :return: True/False
   """
    if len(arr) == len(set(arr)):
        return False
    else:
        return True


def custom_exception_handler(exc, context):
    # Call REST framework's default exception handler first,
    # to get the standard error response.
    response = exception_handler(exc, context)

    # Now add the HTTP status code to the response.
    # if response is not None:
    #     response.data['status_code'] = response.status_code

    # Now add the HTTP status code to the response.
    if 'host_country' in response.data:
        error_msg = {"message": "Invalid Host Country"}
        response.data = error_msg

    if 'dual_nationality' in response.data:
        error_msg = {"message": "Invalid Dual Nationality"}
        response.data = error_msg

    if 'nationality_1' in response.data:
        error_msg = {"message": "Invalid Primary Nationality Country"}
        response.data = error_msg

    if 'nationality_2' in response.data:
        error_msg = {"message": "Invalid Second Nationality Country"}
        response.data = error_msg

    if 'country_of_residence' in response.data:
        error_msg = {"message": "Invalid Residing Country"}
        response.data = error_msg

    if 'mailing_address_country' in response.data:
        error_msg = {"message": "Invalid Mailing Country"}
        response.data = error_msg

    if 'occupation_type' in response.data:
        error_msg = {"message": "Invalid Occupation Type"}
        response.data = error_msg

    if 'designation_status' in response.data:
        error_msg = {"message": "Invalid Designation"}
        response.data = error_msg

    if 'position_status' in response.data:
        error_msg = {"message": "Invalid Position"}
        response.data = error_msg

    if 'official_status' in response.data:
        error_msg = {"message": "Invalid Official"}
        response.data = error_msg

    if 'nature_of_business' in response.data:
        error_msg = {"message": "Invalid Nature of Business"}
        response.data = error_msg

    if 'product_usage' in response.data:
        error_msg = {"message": "Invalid Intended Product & Service"}
        response.data = error_msg

    if 'country_1' in response.data:
        error_msg = {"message": "Invalid Main Country"}
        response.data = error_msg

    if 'country_2' in response.data:
        error_msg = {"message": "Invalid Other Country"}
        response.data = error_msg

    if 'delivery_channel' in response.data:
        error_msg = {"message": "Invalid Onboarding Mechanism"}
        response.data = error_msg

    if 'mandatory_high_risk' in response.data:
        error_msg = {"message": "Invalid Mandatory High Risk"}
        response.data = error_msg

    if 'political_exposure_status' in response.data:
        error_msg = {"message": "Invalid PIP/PEP from Staff Knowledge"}
        response.data = error_msg

    if 'international_payment_status' in response.data:
        error_msg = {"message": "Invalid Make International Transfer"}
        response.data = error_msg

    if 'non_field_errors' in response.data:
        print(response.data)
        try:
            error_data = response.data
            errors = []
            temp = []
            for k, v in error_data.items():
                errors.extend(v)
            for error in errors:
                temp.append(vars(error))
            error_code = temp[0]

            if 'invalid_nationality_1' in error_code.values():
                error_msg = {"message": "Invalid Primary Nationality Country"}
                response.data = error_msg
            if 'invalid_nationality_2' in error_code.values():
                error_msg = {"message": "Invalid Second Nationality Country"}
                response.data = error_msg
            if 'invalid_nationalities' in error_code.values():
                error_msg = {"message": "Both Nationalities cannot be same"}
                response.data = error_msg
            if 'incomplete_occupation_details' in error_code.values():
                error_msg = {"message": "Incomplete Designation/Position/Official Details"}
                response.data = error_msg
            if 'incomplete_country_details' in error_code.values():
                error_msg = {"message": "Invalid International Transfer country"}
                response.data = error_msg
            if 'incomplete_details' in error_code.values():
                error_msg = {"message": "Both International Transfer countries cannot be same"}
                response.data = error_msg
        except Exception as e:
            error_msg = {"message": "Invalid Input"}
            response.data = error_msg

    return response
