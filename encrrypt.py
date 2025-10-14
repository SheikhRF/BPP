from cryptography.fernet import Fernet
import json

# Load the key from the .key file
with open('filekey.key', 'rb') as f:
    key = f.read()

# Create a Fernet object using the key
fernet = Fernet(key)

# Open the file to be encrypted in binary read mode
with open('bank_data.json', 'r') as f:
    original = json.load(f)
    original = json.dumps(original).encode()  # Convert JSON object to bytes    

# Encrypt the file content
encrypted = fernet.encrypt(original)
print(encrypted)

# Overwrite the original file with the encrypted data
with open('bank_data.enc', 'wb') as f:
   f.write(encrypted)

with open('bank_data.json', 'rb') as f:
    original = f.read()

decrypted = fernet.decrypt((encrypted))
print(decrypted)
data = json.loads(decrypted.decode())
print(data)