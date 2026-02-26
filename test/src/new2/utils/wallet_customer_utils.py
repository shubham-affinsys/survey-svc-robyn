import logging

import urllib3

tenant = "bbmaster"

from django.db import transaction
from rest_framework import serializers, status
from rest_framework.response import Response

from users.mutators.user import update_kyc_user
from users.selectors.user import UserSelector
from users.utils.pubsub import publish_to_service

logger = logging.getLogger(__name__)
urllib3.disable_warnings()


def fetch_customer_kyc(mobile_number: str, email: str, *args, **kwargs):
    kyc_level = "0"
    wallet_required = False
    qr_required = False

    # Check if mobile number in PNG number or not
    if mobile_number.startswith("+675"):
        kyc_level = "1"
        wallet_required = False
        qr_required = False

    return {"kyc_level": kyc_level,
            "is_wallet_required": wallet_required,
            "is_qr_required": qr_required,
            "user_type": "NTB"}


class UpdateKYCSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=50)
    password = serializers.CharField(max_length=150)


def update_customer_kyc(request):
    serializer = UpdateKYCSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user_id = "1234567"  # Dummy cif for bbmaster project
    account_details = [
        {
            "account_number": "123456789",
            "cif": user_id,
            "bank_name": "KINA BANK LTD",
            "branch_name": "Boroko",
            "product_code": "CA",
            "account_type": "CA",
            "account_name": "Customer One",
            "routing_number": "028-101",
            "is_default": 0,
            "additional_details": {
                "idNo": "123456789",
                "acctOpenDate": "10/01/2025",
                "frozenIndicator": "F",
                "acctStatus": "A",
                "accountSubType": "SA"
            }
        }
    ]

    user = UserSelector.get_user_by_uid(request.user.user_id)
    with transaction.atomic():
        update_kyc_user(user, "3")
        user.cif = user_id
        # user.cif = "24567"
        user.user_type = "ETB"
        user.is_qr_required = True
        user.is_wallet_required = True
        user.save()

    publish_to_service(
        exchange="events",
        routing_key=f"events.wallet-customers.subscribe",
        message={
            "phone_number": user.mobile_number,
            "email": user.email,
            "user_name": user.username,
            "tenant": tenant,
            "auth": {"user_id": str(user.uid),
                     "provider": "wallet-customers"},
            "attributes": {
                "kyc_level": "3",
                "cif": user_id,
                # "cif": "24567",
                "user_type": "ETB",
                "is_wallet_required": True,
                "is_qr_required": True
            }
        },
    )

    publish_to_service(
        exchange="wallet_customer_events",
        routing_key="user.upgrade_kyc",
        message={
            "detail": "User KYC Updated successfully",
            "user_id": user.uid,
            "username": user.username,
            "email": user.email,
            "mobile_number": user.mobile_number,
            "tenant": tenant,
            "provider": "wallet-customers",
            "kyc_level": "3",
            "user_details": {
                "kyc_level": "3",
                "is_wallet_required": user.is_wallet_required,
                "is_qr_required": user.is_qr_required,
                "user_type": user.user_type,
                "cif": user.cif
            }

        }
    )

    publish_to_service(
        exchange="events",
        routing_key="user.link_account",
        message={
            "detail": "User Accounts Fetched successfully",
            "user_id": user.uid,
            "username": user.username,
            "email": user.email,
            "mobile_number": user.mobile_number,
            "tenant": tenant,
            "provider": "wallet-customers",
            "account_details": account_details,
        }
    )

    return Response(
        data={"detail": "Update KYC successful!"},
        status=status.HTTP_200_OK,
    )
