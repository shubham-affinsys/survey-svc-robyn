AUTH_TXN_STG_LOG = [
    ['etb', 'etb', True, False, 'unsubscription', 'etb unsubscription', 'unsubscription', 'Yes', 'new unsubscription'],
    ['etb', 'etb', False, True, 'resubscription', 'etb subscription', 'resubscription', '', ''],
    ['etb', 'ntb', True, True, 'subscription', 'ETB-NTB', 'already existing customer', 'Yes', 'new customer'],
    ['etb', 'ntb', False, True, 'subscription', 'ETB-NTB', 'already existing customer', 'Yes', 'new customer'],
    ['ntb', 'etb', True, True, 'subscription', 'NTB-ETB', 'already existing customer', 'Yes', 'new customer'],
    ['ntb', 'etb', False, True, 'subscription', 'NTB-ETB', 'already existing customer', 'Yes', 'new customer'],
    ['ntb', 'ntb', True, False, 'unsubscription', 'ntb unsubscription', 'unsubscription', 'Yes', 'new unsubscription'],
    ['ntb', 'ntb', False, True, 'resubscription', 'ntb subscription', 'resubscription', '', ''],
    ['NA', 'ntb', 'NA', True, 'subscription', 'ntb subscription', 'new subscription', '', ''],
    ['NA', 'etb', 'NA', True, 'subscription', 'etb subscription', 'new subscription', '', '']
]

#NA - No Record