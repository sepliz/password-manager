import bcrypt

def hash_password(password: str):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)

    return hashed, salt

def verify_password(password:str, hashed: bytes):
    return bcrypt.checkpw(password.encode(), hashed)