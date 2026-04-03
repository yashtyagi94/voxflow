from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt

# 🔐 PASSWORD CONFIG
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 🔑 JWT CONFIG (keep secret safe)
SECRET_KEY = "CHANGE_THIS_TO_A_RANDOM_SECRET"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 1 day

# 🔒 PASSWORD FUNCTIONS
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

# 🎫 TOKEN FUNCTION
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
