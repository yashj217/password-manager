import os
from cryptography.fernet import Fernet
# generate a new encryptionkey
def generate_key():
    key = Fernet.generate_key()
    with open("data/secret.key" , "wb") as key_file:
        key_file.write(key)

    print("secret key generated successfully")
#chck if the key exists or not
def initialize_key():
    if not os.path.exists("data/secret.key"):
        print("no key found. generate a new key....")
        generate_key()
    else:
        print("existing key found.")
#readds the saved encryption key
def load_key():
     with open("data/secret.key","rb") as key_file:
      key = key_file.read()
     return key

#encrypts a palin text password
def encrypt_password(password):
    key = load_key()
    fernet = Fernet(key)
    password_bytes = password.encode()
    encrypted_password = fernet.encrypt(password_bytes)
    return encrypted_password


#decrypts an encrypted password
def decrypt_password (encrypted_password):
    key= load_key()
    fernet = Fernet(key)
    decrypted_password = fernet.decrypt(encrypted_password)
    decrypted_password = decrypted_password.decode()
    return decrypted_password
if __name__ == "__main__":
    initialize_key()







