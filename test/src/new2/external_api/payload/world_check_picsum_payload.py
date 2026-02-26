from ..config.journey_config import BASE_HEADER


def world_check_picsum_payload(data: dict):

    if 'results' not in data.keys():
        data['results'] = []
    header = BASE_HEADER
    request_id = header['requestUUId']
    payload = {
        'template': 'FCB Zambia World Check Report',
        'data': {
            'client': 'fcb',
            'txn_template': 'FCB Zambia World Check Report',
            'file_type': 'pdf',
            'data': data
        }}
    return header, request_id, payload
