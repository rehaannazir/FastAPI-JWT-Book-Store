from fastapi import APIRouter, Depends, status, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.logger import logger
from app.auth.schemas import userCreate, userLogin, Token
from app.auth.model import User
from app.auth.passward import verify_passward, hashing_passward
from app.auth.jwt_handler import encode_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user (user : userCreate, session: Session = Depends(get_session)):

    db_user = session.exec(
    select(User).where(User.username == user.username)
    ).first()

    if db_user :

        logger.warning(f"User {user.username} is already registered")

        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="User already registered"
        )
    
    new_user = User(
        username=user.username,
        passward_hash=hashing_passward (user.passward)
    )
    
    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    logger.info(f"New user {user.username} is created successfully")

    return {
        "message" : "User is created successfully"
    }

@router.post("/login", response_model=Token, status_code=status.HTTP_200_OK)
def login_user(user : userLogin, session : Session = Depends(get_session)):

    db_user = session.exec(select(User).where(user.username == User.username)).first()

    if not db_user or not verify_passward(user.passward, db_user.passward_hash):

        logger.warning(f"{user.username} put invalid credentials")

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail = "Invalid Credentials"
        )
    
    token = encode_access_token({"sub" : db_user.username})

    logger.info(f"{user.username} is logged in successfully")

    return {
        "access_token" : token,
        "token_type" : "bearer"
    }