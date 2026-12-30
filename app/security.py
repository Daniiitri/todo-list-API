from passlib.context import CryptContext
from datetime import timezone, timedelta, UTC, datetime
import jwt
from app.config import settings 


def hash_password(password: str) -> str:
    pwd_context = CryptContext(schemes = ["bcrypt"])
    return pwd_context.hash(password)

def create_access_token(user_id: int) -> str:
    sub = str(user_id)
    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": sub,
        "exp": exp
    }
    encode_jwt = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encode_jwt