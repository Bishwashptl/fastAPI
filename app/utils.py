from passlib.context import CryptContext

# passlib reference for password hashing
pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")  # its actually setting which algorithm we want to use to hash our password, we choose 'bcrypt'

def hash_pass(password: str):
    return pwd_context.hash(password)

# returns true if the hash value of attempted password matches the saved hashed password in the database othewise returns false

