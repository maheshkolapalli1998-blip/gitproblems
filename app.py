import boto3
import base64
from cryptography.fernet import Fernet

kms = boto3.client('kms')

key_id = "arn:aws:kms:us-west-2:123456789012:key/abcd-1234-efgh-5678"

# Generate data key
response = kms.generate_data_key(KeyId=key_id, KeySpec='AES_256')
plaintext_key = response['Plaintext']
encrypted_key = response['CiphertextBlob']

# Convert AES key to Fernet key format
fernet_key = base64.urlsafe_b64encode(plaintext_key[:32])
f = Fernet(fernet_key)

# Encrypt file
with open("input.txt", "rb") as file:
    encrypted_data = f.encrypt(file.read())

with open("output.enc", "wb") as file:
    file.write(encrypted_data)

print("File encrypted successfully!")

