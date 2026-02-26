from base64 import b64encode, b64decode

from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA
import os

TENANT = os.getenv("TENANT", "dib")

with open(f"client_metadata/{TENANT}/keys/rsa_public.pem", "rb") as rsa_pubkey:
    encryptor = PKCS1_v1_5.new(RSA.importKey(rsa_pubkey.read()))

# result = b64encode(encryptor.encrypt('Treasure'.encode('utf-8'))).decode('utf-8')
