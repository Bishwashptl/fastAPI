from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional
from pydantic.types import conint

# 1) defines schema for user to input like
# It defines how our data should look like when the clien send data to the api
class PostBase(BaseModel):
    title: str     # the client must provide this value while posting
    content: str    # this is also compulsory
    published: bool = True  # but this field is not compulsory if the user provide the value of this field, the value of this field changes accordingly but if user doesn't provide this value the default value will be True
    
# so basically we are creating a parent class called PostBase\
# and for defining our schema we create different classes for different purpose and extends that class to PostBase
# so that it uses all of it's fields
# like here the CreatePost is doing        
class CreatePost(PostBase):
    pass    

# defines a schema or it's like a format in which the user has to give data, otherwise there will be error        
class UserBase(BaseModel):
    email: EmailStr

# defines a format or schema that we will send the data back to the user   
class UserResponse(UserBase):
    created_at: datetime
    id: int
    
    class config:
        orm_mode = True

# defines schema for us to send response to the user
class PostResponse(PostBase):
    created_at: datetime
    id: int
    owner_id: int
    owner: UserResponse
    
    class config:
        orm_mode = True

# format to send all_post at a time
class PostOut(BaseModel):
    Post: PostResponse
    votes: int
    
    class config:
        orm_mode = True
    
    
    
    
class CreateUser(UserBase):
    password: str
    pass  
  
 
# for login purpose
class LoginUser(BaseModel):
    email: EmailStr
    password: str
    
class Token(BaseModel):
    access_token: str
    token_type: str    
                   
class TokenData(BaseModel):
    id: Optional[str] = None
                       
class Vote(BaseModel):
    post_id: int
    dir: int