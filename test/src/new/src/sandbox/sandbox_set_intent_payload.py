def run():
    global slot_original_message
    global slot_curr_intent
    global slot_curr_intent
    global intent
    global slot_curr_intent
    global slot_curr_intent
    slot_original_message = original_message
    slot_curr_intent=intent[0]
    intents_map = {
        "hi": "hi",
        "tradeFinance": "Trade Finance",
        "cashManagement": "Cash Management",
        "fxTransactions": "FX Transactions",
        "newLcRequest": "New LC Request",
        "applyTradeLoan": "Apply Trade Loan",
        "viewOpenLc": "View Open LC",
        "viewTransactions": "View Transactions",
        "fundTransfer": "Fund Transfer",
        "paymentScheduling": "Payment Scheduling",
        "transactionHistory": "Transaction History",
        "applyWorkingCapitalLoan": "Apply Working Capital Loan",
        "currencyExchangeRate": "Currency Exchange Rate",
        "newFxTransactionRequest": "New FX Transaction Request",
        "viewFxTransactions": "View FX Transactions",
        "applyFxHedgingLoan": "Apply FX Hedging Loan",
        "fallback": "",
        "mainMenu": "Main Menu",
        "batchPayments": "Batch Payments",
        "cancel": "Cancel",
        "paymentStatus": "Payment Status",
        "documentDispatchStatus": "Document Dispatch Status",
        "receiptFunds": "Receipt Funds",
        "settlementDetails": "Settlement Details",
        "copySwiftMessage": "Copy Swift Message",
        "systemSetup": "System Setup",
        "fdAdvice": "FD Advice",
        "airwayBillDetails": "Airway Bill Details",
        "complaint": "Enquiry",
        "query": "Enquiry",
        "inquiry":"Enquiry",
        "requestStatus": "Request Status",
        "balanceInquiry": "Account Inquiry",
        "accountBalance":"Account Balance",
        "amendLc":"Amend LC",
        "bankGauranteeIssue":"Bank Gaurantee Issue",
        "trackTradeTransaction":"Track Trade Transaction",
        "corporateCardManagement": "Corporate Card Management",
        "lonManagement": "Loan Management",
        "cardLimitManagement": "Card Limit Management",
        "loanRepayment": "Loan Repayment",
        "corporateLoanManagement": "Corporate Loan Management",
        "renewExistingDeposit": "Renew Existing Deposit",
        "openNewDeposit": "Open New Deposit",
        "depositsAndInvestments": "Deposits And Investments",
        "placeNewCorporateFixedDeposit": "Place New Corporate Fixed Deposit",
        "corporateFixedDepositPlacement": "Corporate Fixed Deposit Placement",
        "renewExistingCorporateDeposit": "Renew Existing Corporate Deposit",
        "checkCorporateCallDepositRates": "Check Corporate Call Deposit Rates",
        "purchaseInvestment": "Purchase Investment",
        "redeemAndSellInvestment": "Redeem And Sell Investment",
        "corporateInvestmentsAndTreasury": "Corporate Investments And Treasury",
        "complianceCheck" : "Compliance Check" 
    }
    
    slot_curr_intent=intents_map.get(slot_curr_intent,slot_curr_intent)
