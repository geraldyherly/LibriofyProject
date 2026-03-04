from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    """verifikasi password."""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Menghasilkan hash dari password."""
    return pwd_context.hash(password)
