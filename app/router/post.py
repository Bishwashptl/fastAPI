from ..schema import CreatePost,PostResponse,PostOut
from typing import List,Optional
from sqlalchemy.orm import Session
from .. import models,oauth2
from fastapi import Response,status,HTTPException,Depends,APIRouter
from ..database import get_db
from sqlalchemy import func

  
router = APIRouter(
    prefix="/posts", # this sets the path for all of the paths opration we have made down so far, its just set the prefix. meaning that every route of this file starts with '/posts' so that we can remove the hardcoded same path from all of our routers
    tags=['Posts']
)

'''
Notes:
      1) The paths must meet the standard conventions, like always using plural words in paths
'''

# CODE FOR HANDELING REQUEST FOR POST TABLE 
# get request to return all posts

'''
--> Description of arguments below:
db: its actually somehow internally contacting database and giving and receiving data between client and database
Current_user: it actually authenticating whether the user trying to access data in logged in or not
limit: it is to set query parameter so that client can restrict how many post they want, its a method to apply query parameters in sqlalchemy
search: its also a query paramenter to allow search 
'''
@router.get("/",response_model=List[PostOut])
def get_all_posts(db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user),limit: int = 10,skip: int = 0,search: Optional[str] = ""):
    '''
    <--SQL Method-->
    cursor.execute("""SELECT * FROM posts""")
    posts = cursor.fetchall()
    '''
    
    # to send the only posts that is created by the logged user we have to do following changes in the query below as follows:
    # posts = db.query(models.Post).filter(models.Post.owner_id == current_user.id).all()
    

    #posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()   <-- without joins -->
    # filter function is used to search posts that mathches a specific keyword which is sent by the frontend
    # limit function is used to restrict number of post to be fetched from the database
    # offset skip first 1 or 2 or upto any number provided by the fontend posts and fetch there after
    posts = db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id,isouter = True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    if posts == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="No content found")
    
    return posts

# get request handelling for specific id at posts
@router.get("/{id}",response_model = PostOut)
def get_post(id: int,db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):   # the type of id is str so we need to convert it into integer
    '''
    <-- SQL Method -->
    cursor.execute("""SELECT * FROM posts WHERE id = %s""",(str(id),))
    post = cursor.fetchone()
    '''
    
    
    
    post = db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id,isouter = True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail = f"post with id {id} was not found") # if the client is serching for post that doesn't exist in our database then we throw error and show meaningfull message to frontend
        
    # to send the only posts that is created by the logged user we have to do following changes in the code below as follows:
    #if post.owner_id != int(current_user.id): but for our current application we don't apply that.
    #    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Forbidden, post with id {id} is not created by you.")
    return post


# post request handelling at posts
@router.post("/", status_code = status.HTTP_201_CREATED, response_model= PostResponse)
def create_Post(post: CreatePost, db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    '''
    <--SQL method-->
    cursor.execute("""INSERT INTO posts(title,content,published) VALUES(%s,%s,%s) RETURNING *""",(post.title,post.content,post.published))
    post = cursor.fetchone() # fetching the post we just created
    connection.commit()      # saving that post to the database
    '''
    # here owner_id=current_user.id is setting the foreignKey field owner_id to the current user's id who has logined, so that whenever a user create a post he don't have to send his id in the request json, we just grab that from current user to know its id.
    new_post = models.Post(owner_id=current_user.id,**post.model_dump(mode='python')) # this will first convert the post pydantic model into a dictnary and then unpack it for putting value at correct position
    db.add(new_post) # put the new post in the database
    db.commit() # it saves the new post in the database
    db.refresh(new_post)  # returns the new post we just created
    return new_post


# Delete request handelling at posts
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    '''
    <-- SQL Method -->
    cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id),))
    post_to_delete = cursor.fetchone()
    connection.commit()
    '''
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} was not found.")
    
    # now if the user is trying to delete a post, first check if that post is his own post or not, meaning if it is not created by this user then he can't delete this post and if he has created this post he can delete his post
    if post.owner_id != int(current_user.id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Forbidden, you can't delete other's post.")
    
    post_query.delete(synchronize_session = False)
    db.commit()
        
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# Update request handelling at posts
@router.put("/{id}", status_code= status.HTTP_200_OK,response_model=PostResponse)
def update_post(id: int, post: CreatePost,db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    '''
    <-- sql Method -->
    cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",(post.title,post.content,str(post.published),str(id)))
    post_to_update = cursor.fetchone()
    connection.commit()
    '''
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post_to_update = post_query.first()
    if post_to_update == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id {id} was not found.")
    
    # now if the user is trying to update a post, first check if that post is his own post or not, meaning if it is not created by this user then he can't update this post and if he has created this post he can update his post
    if post_to_update.owner_id != int(current_user.id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Forbidden, you can't update other's post.")
    
    post_query.update(post.model_dump(mode='python'),synchronize_session = False)
    db.commit()
    return post_query.first()