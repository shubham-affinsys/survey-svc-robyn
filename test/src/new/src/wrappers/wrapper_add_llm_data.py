#wrapper
from core.utils import wrappers
import logging
import time
logger = logging.getLogger(__name__)
from channels_interface.controllers.utils import get_channel_object
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
      slot_original_message = self.slots.get("original_message")
      slot_curr_intent= self.slots.get("intent")
      if type(slot_curr_intent) == list:
        slot_curr_intent = slot_curr_intent[0]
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
      if slot_curr_intent=="fallback":
        slot_curr_intent=""
      slot_llm_request_data = {
        "service_name": "chatbot",
        "query": {
            "Question": slot_original_message
        },
        "params": {"LC Profile" : self.slots.get("slot_profile")},
        "intent":slot_curr_intent,
        "channel_id":  self.slots.get("channel_id"),
        "channel_code":  self.slots.get("channel_code"),
        "session_id": self.slots.get("slot_session_id"),
        "message_id":  self.channel.get_message_id(),
        "user_profile": self.slots.get("slot_profile")
        }

      slot_curr_intent=intents_map.get(slot_curr_intent,slot_curr_intent)
      slot_llm_conversation_summary =  self.slots.get("slot_llm_conversation_summary") if self.slots.get("slot_llm_conversation_summary") else {}
          
      slot_llm_conversation_summary['intent'] = slot_curr_intent
      slot_llm_request_data.update(slot_llm_conversation_summary)
      self.slots['slot_llm_request_data'] = slot_llm_request_data
      print(slot_llm_request_data)