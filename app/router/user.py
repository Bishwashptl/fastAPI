from ..schema import CreateUser,UserResponse
from sqlalchemy.orm import Session
from .. import models
from fastapi import status,HTTPException,Depends,APIRouter
from ..database import get_db
from ..utils import hash_pass


router = APIRouter(
    prefix="/users",  # this sets the path for all of the paths opration we have made down so far, its just set the prefix. meaning that every route of this file starts with '/users' so that we can remove the hardcoded same path from all of our routers
    tags=['Users']
)

# CODE FOR HANDELING REQUEST FOR USER TABLE
# Get request handelling for user with specific ID
@router.get("/{user_id}",response_model=UserResponse)
def get_user(user_id: int,db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"user with id {user_id} was not found") # if the client is serching for post that doesn't exist in our database then we throw error and show meaningfull message to frontend
    return user
    
# Post request handelling to create new user
@router.post("/", status_code=status.HTTP_201_CREATED,response_model = UserResponse)
def create_user(user: CreateUser,db: Session = Depends(get_db)):
    # hashing the password before it get stored in the database
    # hashing the password and storing it in hased_pass
    user.password = hash_pass(user.password)  # then again we are setting the password in the user object equal to the new hashed password
    try:
        new_user = models.User(**user.model_dump(mode='python')) # this will first convert the post pydantic model into a dictnary and then unpack it for putting value at correct position
        db.add(new_user) # put the new post in the database
        db.commit() # it saves the new post in the database
        db.refresh(new_user)  # returns the new post we just created
        return new_user
    except:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"User {user.email} already exist.")
