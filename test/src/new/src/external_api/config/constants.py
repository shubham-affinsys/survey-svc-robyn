SUCCESS = 'Success'
FAILED = 'failed'
ERROR = 'Error'
RESPONSE = 'Response'
REQUEST = 'Request'
CONNECTION_ERROR = 'Connection Error'
TIMEOUT_ERROR = 'Timeout Error'
UNHANDLED_EXCEPTION = 'Unhandled Exception'
STANDARD_EXCEPTION = 'Standard Exception'
API_STATUS_OTHER_THAN_200 = 'API Status Other than 200'
INVALID_RESPONSE_FORMAT = 'Invalid Response Format'
DATA_KEY_MISSING = 'Data key Missing in API Response'
MALFORMED_API_RESPONSE = 'Malformed API Response'
INVALID_API_STATUS = 'Invalid API Status'
NO_CIF_FOUND = "Oops!, cannot find any accounts linked to provided CIF"
ACCOUNT_CREATION_FAILED = "Account Creation Failed"
SOURCE_BRANCH = 'SOURCEBRANCH'
CURRENT_TENANT = 'bbmaster'
TPIN_SUCCESS = 'Tax Payer Details are Valid'
Timeout = "Timeout"
CONTENT_TYPE_MAPPING = {
    "jpeg": "image/jpeg",
    "jpg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "webp": "image/webp",
    "zip": "application/zip",
    "7z": "application/x-7z-compressed",
    "webm": "video/webm",
    "opus": "video/ogg",
    "ogv": "video/ogg",
    "mp4": "video/mp4",
    "x-matroska": "video/x-matroska",
    "mkv": "video/x-matroska",
    "m4a": "audio/mp4",
    "m3u8": "application/x-mpegURL"
}
API_HEADERS = {"Content-Type": "text/xml"}
API_HEADERS_JSON = {"Content-Type": "application/json"}

QUEUE_NAME_MAPPINGS = {
    "QAMEND": "In Progress",
    "QREJECT": "Rejected",
    "QBUSINESSHEAD": "Under Review from Business Head",
    "QREVIEWER": "Under Review from RBO Reviewer",
    "QCHECKER": "Under Review from RBO Checker",
    "QGOVERNANCE": "Pending Governance",
    "QCOMPLIANCE": "Pending Verification from Compliance",
    "QSUCCESS": "COMPLETE",
    "QEXCEPTION": "API FAILED",
    "QREMEDIATE": "In Remediation",
}

READABLE_QUEUE_CODES = {
    "QAMEND": "Amend Queue",
    "QREJECT": "Rejected Queue",
    "QBUSINESSHEAD": "Business Head Queue",
    "QREVIEWER": "RBO Reviewer Queue",
    "QCHECKER": "RBO Checker Queue",
    "QGOVERNANCE": "Governance Queue",
    "QCOMPLIANCE": "Compliance Queue",
    "QSUCCESS": "Success Queue",
    "QEXCEPTION": "Exception Queue",
    "QREMEDIATE": "Remediation Queue",
}

currency_mappings = {"KES": 22, "USD": 1, "GBP": 4, "EUR": 19, "ZAR": 23}
charges_mappings = {"SAVINGS": 1000.0, "CURRENT": 2000.0}
formatted_account_category_mapping = {"SAVINGS": "Savings", "CURRENT": "Current"}

inDbLnsInterestIdInterest_mapping = {
    "31715": "36000",
    "31310": "36000",
    "31130": "36000",
    "31131": "36000",
    "31132": "36000",
    "31105": "36000",
    "31400": "36000",
    "31200": "36000",
    "31730": "30089",
    "31731": "30089",
    "31732": "30089",
    "31808": "30089",
    "31810": "30080",
    "31703": "30089",
    "31718": "30089",
    "31521": "31700",
    "31705": "31700",
    "31600": "31700",
    "31531": "31700",
    "31202": "37000",
    "31232": "37000",
    "31231": "37000",
    "31230": "37000",
    "31204": "37000",
    "31203": "37000",
    "31201": "37000",
    "31220": "37000",
    "31222": "37000",
    "31221": "37000",
    "31710": "30089",
    "31720": "30080",
    "31300": "36000",
}
inCrnLnsInterestIdInterest_mapping = {
    "31715": "31715",
    "31310": "31108",
    "31130": "31130",
    "31131": "31130",
    "31132": "31130",
    "31105": "31105",
    "31400": "31400",
    "31200": "31200",
    "31730": "31716",
    "31731": "31716",
    "31732": "31716",
    "31808": "900",
    "31810": "900",
    "31703": "900",
    "31718": "900",
    "31521": "900",
    "31705": "900",
    "31600": "900",
    "31531": "900",
    "31202": "31202",
    "31232": "31204",
    "31231": "31204",
    "31230": "31204",
    "31204": "31204",
    "31203": "31203",
    "31201": "31201",
    "31220": "31201",
    "31222": "31201",
    "31221": "31201",
    "31710": "900",
    "31720": "900",
    "31300": "31300",
}
