from datetime import datetime, timedelta
from jose import jwt

SECRET_KEY = "nexara-is-an-ai-company"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRES = 30

def encode_access_token(data : dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRES)

    to_encode.update({"exp" : expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token : str):

    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])