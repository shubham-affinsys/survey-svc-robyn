from datalens.services.utils import run_query_filter
from rest_framework.response import Response

property = {
    "type": "select",
    "title": "User Intent ",
    "return_key": "User_Intent___in",
    "request_method": "GET",
    "service": "datalens",
    "data": [
        {"display_value": "purchaseInvestment", "api_value": "purchaseInvestment"},
        {"display_value": "viewOpenLc", "api_value": "viewOpenLc"},
        {"display_value": "batchPayments", "api_value": "batchPayments"},
        {"display_value": "hi", "api_value": "hi"},
        {"display_value": "airwayBillDetails", "api_value": "airwayBillDetails"},
        {"display_value": "agent", "api_value": "agent"},
        {
            "display_value": "corporateCardManagement",
            "api_value": "corporateCardManagement",
        },
        {
            "display_value": "documentDispatchStatus",
            "api_value": "documentDispatchStatus",
        },
        {
            "display_value": "newFxTransactionRequest",
            "api_value": "newFxTransactionRequest",
        },
        {
            "display_value": "redeemAndSellInvestment",
            "api_value": "redeemAndSellInvestment",
        },
        {"display_value": "applyFxHedgingLoan", "api_value": "applyFxHedgingLoan"},
        {"display_value": "fxTransactions", "api_value": "fxTransactions"},
        {
            "display_value": "corporateFixedDepositPlacement",
            "api_value": "corporateFixedDepositPlacement",
        },
        {
            "display_value": "placeNewCorporateFixedDeposit",
            "api_value": "placeNewCorporateFixedDeposit",
        },
        {"display_value": "cashManagement", "api_value": "cashManagement"},
        {
            "display_value": "checkCorporateCallDepositRates",
            "api_value": "checkCorporateCallDepositRates",
        },
        {"display_value": "complianceCheck", "api_value": "complianceCheck"},
        {"display_value": "mainMenu", "api_value": "mainMenu"},
        {"display_value": "requestStatus", "api_value": "requestStatus"},
        {"display_value": "viewTransactions", "api_value": "viewTransactions"},
        {"display_value": "enquiry", "api_value": "enquiry"},
        {"display_value": "inquiry", "api_value": "inquiry"},
        {"display_value": "transactionHistory", "api_value": "transactionHistory"},
        {"display_value": "copySwiftMessage", "api_value": "copySwiftMessage"},
        {"display_value": "applyTradeLoan", "api_value": "applyTradeLoan"},
        {"display_value": "fdAdvice", "api_value": "fdAdvice"},
        {"display_value": "amendLc", "api_value": "amendLc"},
        {"display_value": "paymentScheduling", "api_value": "paymentScheduling"},
        {"display_value": "fallback", "api_value": "fallback"},
        {"display_value": "settlementDetails", "api_value": "settlementDetails"},
        {"display_value": "viewFxTransactions", "api_value": "viewFxTransactions"},
        {"display_value": "paymentStatus", "api_value": "paymentStatus"},
        {"display_value": "complaint", "api_value": "complaint"},
        {
            "display_value": "renewExistingCorporateDeposit",
            "api_value": "renewExistingCorporateDeposit",
        },
        {"display_value": "currencyExchangeRate", "api_value": "currencyExchangeRate"},
        {
            "display_value": "corporateInvestmentsAndTreasury",
            "api_value": "corporateInvestmentsAndTreasury",
        },
        {
            "display_value": "applyWorkingCapitalLoan",
            "api_value": "applyWorkingCapitalLoan",
        },
        {"display_value": "balanceInquiry", "api_value": "balanceInquiry"},
        {"display_value": "cancel", "api_value": "cancel"},
        {
            "display_value": "trackTradeTransaction",
            "api_value": "trackTradeTransaction",
        },
        {"display_value": "tradeFinance", "api_value": "tradeFinance"},
        {"display_value": "cardLimitManagement", "api_value": "cardLimitManagement"},
        {"display_value": "newLcRequest", "api_value": "newLcRequest"},
        {"display_value": "accountBalance", "api_value": "accountBalance"},
        {"display_value": "systemSetup", "api_value": "systemSetup"},
        {"display_value": "receiptFunds", "api_value": "receiptFunds"},
        {"display_value": "bankGauranteeIssue", "api_value": "bankGauranteeIssue"},
        {"display_value": "fundTransfer", "api_value": "fundTransfer"},
    ],
    "dependency": [],
    "config": {},
}
nlq = "the different user flows triggered in bot conversations"
profile_nlq = ""
service_nlq = "Retrieve the different user flows triggered in bot conversations."
service_query = "SELECT DISTINCT intent FROM analytics_mashreqdemo.message_log WHERE source = 'user'"
profile_query = ""


def callback(request, *args, **kwargs):
    response = run_query_filter(
        service_sql=service_query, profile_sql=profile_query, request=request
    )
    return Response(response)