from rest_framework import serializers
import logging
from rest_framework.response import Response
from rest_framework import status


# Setup logger
logger = logging.getLogger(__name__)
#hi

# Define lists
mobile_banking = [
    'RT001', 'RT002', 'RT003', 'RT004', 'RT005', 'RT006', 'RT007', 'RT008',
    'RT009', 'RT010', 'RT011', 'RT012', 'RT013', 'RT014', 'RT015', 'RT016',
    'RT017', 'RT018', 'RT019', 'RT020', 'RT021', 'RT022', 'RT023', 'RT024',
    'RT025', 'RT026', 'RT027', 'RT028', 'RT029', 'RT030', 'RT031', 'RT032',
    'RT033', 'RT034', 'RT035', 'RT036', 'RT037', 'RT038', 'RT039', 'RT040',
    'RT041', 'RT042', 'RT043', 'RT044', 'RT045', 'RT046', 'RT047', 'RT048',
    'RT049', 'RT050', 'RT051', 'RT052', 'RT053', 'RT054', 'RT055', 'RT056',
    'RT057', 'RT058', 'RT059', 'RT060', 'RT061', 'RT062', 'RT063', 'RT064',
    'RT065', 'RT066', 'RT067', 'RT068', 'RT069', 'RT070', 'RT071', 'RT072',
    'RT073', 'RT074', 'RT075', 'RT076', 'RT077', 'RT078', 'RT079', 'RT080',
    'RT081', 'RT082', 'RT083', 'RT084', 'RT085', 'RT086', 'RT087', 'RT088',
    'RT089', 'RT090', 'RT091', 'RT092', 'RT093', 'RT094', 'RT095', 'RT096',
    'RT097', 'RT098', 'RT099', 'RT100', 'RT101', 'RT102', 'RT103', 'RT104'] + [
        'JT001', 'JT002', 'JT003', 'JT004', 'JT005', 'JT006', 'JT007', 'JT008',
        'JT009', 'JT010', 'JT011', 'JT012', 'JT013', 'JT014', 'JT015', 'JT016',
        'JT017', 'JT018', 'JT019', 'JT020', 'JT021', 'JT022', 'JT023', 'JT024',
        'JT025', 'JT026', 'JT027', 'JT028', 'JT029', 'JT030', 'JT031', 'JT032',
        'JT033', 'JT034', 'JT035', 'JT036', 'JT037', 'JT038', 'JT039', 'JT040',
        'JT041', 'JT042'
    ]
internet_banking = mobile_banking
sms_alerts = mobile_banking
statements = mobile_banking
whizz_banking = mobile_banking
cheque_book = [
    'RT008', 'RT050', 'RT009', 'RT051', 'RT010', 'RT052', 'RT011', 'RT053',
    'RT012', 'RT054', 'RT013', 'RT055', 'RT014', 'RT056', 'RT015', 'RT057',
    'RT016', 'RT058', 'RT017', 'RT059', 'RT018', 'RT060', 'RT026', 'RT068',
    'RT027', 'RT069', 'RT028', 'RT070', 'RT029', 'RT071', 'RT030', 'RT072',
    'RT031', 'RT073', 'RT032', 'RT074', 'RT033', 'RT075', 'RT034', 'RT076',
    'RT035', 'RT077', 'RT036', 'RT078', 'RT037', 'RT079', 'RT038', 'RT080',
    'RT040', 'RT082', 'RT041', 'RT083'] + [
        'JT008', 'JT026', 'JT009', 'JT027', 'JT010', 'JT028', 'JT011', 'JT029',
        'JT012', 'JT030', 'JT013', 'JT031', 'JT014', 'JT032', 'JT015', 'JT033',
        'JT016', 'JT034', 'JT017', 'JT035', 'JT018', 'JT036', 'JT037', 'JT040',
        'JT038', 'JT041', 'JT039', 'JT042'
    ]
debit_card = [
    'RT011', 'RT053', 'RT012', 'RT054', 'RT013', 'RT055', 'RT014', 'RT056',
    'RT015', 'RT057', 'RT016', 'RT058', 'RT017', 'RT059', 'RT029', 'RT071',
    'RT030', 'RT072', 'RT031', 'RT073', 'RT032', 'RT074', 'RT033', 'RT075',
    'RT034', 'RT076', 'RT035', 'RT077', 'RT037', 'RT079', 'RT040', 'RT082'] + [
        'JT011', 'JT029', 'JT012', 'JT030', 'JT013', 'JT031', 'JT014', 'JT032', 
        'JT015', 'JT033', 'JT016', 'JT034', 'JT017', 'JT035', 'JT037', 'JT040'
    ]

class EntrySerializer(serializers.Serializer):
    entry = serializers.CharField(required=True, max_length=50)

def get_accessory(prod_key):
    lists = {
        "mobile_banking": mobile_banking,
        "internet_banking": internet_banking,
        "sms_alerts": sms_alerts,
        "statements": statements,
        "cheque_book": cheque_book,
        "debit_card": debit_card,
        "whizz_banking": whizz_banking,
    }

    result = {key: "yes" if prod_key in value else "no" for key, value in lists.items()}

    return result

def callback(request , **kwargs):
    """
    Check if an entry exists in predefined lists and return a dictionary indicating 
    'yes' or 'no' for each list.
    """
    logger.debug(f"Request data: {request}")
    
    # Validate request data
    serializer = EntrySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    entry = serializer.validated_data.get("entry")
    logger.info(f"Validated Entry: {entry}")
    
    
    result = get_accessory(entry)
    
    return Response(result, status=status.HTTP_200_OK)