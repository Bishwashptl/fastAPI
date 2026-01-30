from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from .. import database,models,utils,oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..schema import LoginUser


router = APIRouter(
    tags=['Authorization']
)

# path for login
@router.post("/login",status_code=status.HTTP_201_CREATED)
def login(user_credential: OAuth2PasswordRequestForm = Depends(),db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == user_credential.username).first() # we first find the user with email provided by the user 
    if not user:                                                                            # If the user with the given email doesn't exit raise an exception, otherwise proceed
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials 1")
    
    # now if the user exists with given email, we must check the password is correct or not
    # to do that, we can think of doing it as:
    # getting the password already saved in the database of that user and matching with the password provided
    # however we have not saved the actual password of the user in the database but we have saved the hashed value of the password
    # so to check if the password given by the user matches the saved password in the database, we cannot reconvert the hashed password into the original one. so we need to hash the attempted password by user and then match those two hashes
    # if they are same then we'll make user login otherwise not
    
    if not utils.pwd_context.verify(user_credential.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials 2")
    access_token = oauth2.create_access_token(data={"user_id": user.id})    
    return {"access_token": access_token,"token_type": "bearer"}   