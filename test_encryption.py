from encryption import *

print("===== Testing Encryption Module =====")

# Create the key if it doesn't exist
initialize_key()

# Original password
password = "Hello123"

print("Original Password :", password)

# Encrypt
encrypted = encrypt_password(password)
print("Encrypted Password:", encrypted)

# Decrypt
decrypted = decrypt_password(encrypted)
print("Decrypted Password:", decrypted)

# Check whether the test passed
if password == decrypted:
    print("\n✅ TEST PASSED")
else:
    print("\n❌ TEST FAILED")