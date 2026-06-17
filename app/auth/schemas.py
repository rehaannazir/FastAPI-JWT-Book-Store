from pydantic import BaseModel

class userCreate(BaseModel):

    username : str
    passward : str

class userLogin(BaseModel):

    username : str
    passward : str

class Token(BaseModel):

    access_token : str
    token_type : str = "bearer"