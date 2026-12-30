# pip install "python-jose[cryptography]"
#pip install bycrypt       



import os
import bcrypt
from jose import jwt,JWTError
from datetime import datetime,timedelta,timezone
from dotenv import load_dotenv

from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials

load_dotenv()

SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","30"))

bearer_scheme = HTTPBearer()

#password hashing 
def hash_password(password):
    return bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    ).decode('utf-8')

#password verificstion 

def verify_password(password,hashed_password):
    return bcrypt.checkpw(
        password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )

#jwt token generation 

def create_access_token(data):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp":expire})


    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm = ALGORITHM
    )

    return token

#jwt token verification
def verify_token(token):
    try:  
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except JWTError:
        return None

#get current logged-in-user
def get_current_user(
        credentials:HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
        token = credentials.credentials 

        payload = verify_token(token)

        if payload is None:
             raise HTTPException(
                  status_code = status.HTTP_401_UNAUTHORIZED,
                  detail = "Invalid or Expiry token"
             )

        return payload 

#role_based authorization 
def require_role(*allowed_roles):
     def role_checker(current_user=Depends(get_current_user)):
          if current_user.get("role") not in allowed_roles:
               raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail = "you are not authorized"
               )
          return current_user
     return role_checker


