from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends, HTTPException, status
from app.auth.jwt_handler import decode_access_token

security = HTTPBearer

def get_user_info(credentials :HTTPAuthorizationCredentials = Depends(security)):

    token = credentials.credentials

    try:

        payload = decode_access_token(token)
        user = payload.get("sub")

        if not user :

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Token"
            )
        
        return user
        
    except Exception:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token Expired/Token Invalid"
        )