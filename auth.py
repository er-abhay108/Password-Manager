import hashlib
import os
import getpass

MASTER_FILE = "master.hash"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_master_password():
    if not os.path.exists(MASTER_FILE):
        print("=== First Time Setup ===")
        password = getpass.getpass("Create Master Password: ")
        with open(MASTER_FILE, "w") as f:
            f.write(hash_password(password))
        print("Master Password Created Successfully!")

def verify_master_password():
    with open(MASTER_FILE, "r") as f:
        saved_hash = f.read()

    password = getpass.getpass("Enter Master Password: ")

    if hash_password(password) == saved_hash:
        print("Access Granted!\n")
        return True
    else:
        print("Wrong Master Password!")
        return False