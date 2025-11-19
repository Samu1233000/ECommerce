from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, HashingError

ph = PasswordHasher()

def hash_password(password: str) -> str:
    try:
        return ph.hash(password)
    except HashingError as e:
        # Log the error if needed
        raise Exception(f"Error hashing password: {str(e)}")
    except Exception as e:
        # Catch any unexpected error
        raise Exception(f"Unexpected error hashing password: {str(e)}")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return ph.verify(hashed_password, plain_password)
    except VerifyMismatchError:
        return False
    except Exception as e:
        # Catch unexpected errors
        raise Exception(f"Unexpected error verifying password: {str(e)}")