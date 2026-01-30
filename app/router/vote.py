from ..schema import Vote
from typing import List,Optional
from sqlalchemy.orm import Session
from .. import models,oauth2
from fastapi import Response,status,HTTPException,Depends,APIRouter
from ..database import get_db


router = APIRouter(
    prefix="/vote",
    tags=["Vote"]
)

@router.post("/",status_code=status.HTTP_201_CREATED)
def vote(vote: Vote, db: Session = Depends(get_db),current_user : int = Depends(oauth2.get_current_user)):
    # first we check whether the post which user want to like or dislike even exist or not, if it doesn't exist then ther is no meaning of querying vote table
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {vote.post_id} was not found. so you can't vote it.")
    # constructing a sql query such that it checks post_id and user_id in the database for a particular vote is same as provided by the user
    # then we are executing that query in our database
    vote_query = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id)
    vote_found = vote_query.first()
    # if dir = 1, means the user want to vote a post
    # if dir = 0, menas the user has already votted a post, now he want to remove that vote from the post, like sometime we like a facebook post, then we again click on the like button and remove that like
    if vote.dir == 1:
        # now we check if the vote_found is a valid vote, meaning the database has returned a vote object
        # because if the vote_found is valid or not None, meaning there is already a vote entry for the post which user is wanting to vote
        # in that case raise exception that user has already voted for the post
        # if vote_found is None, meaning that there is no such vote record in the database, so we create that vote and associate the user with that vote
        if vote_found:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {current_user.id} has already voted on this post {vote.post_id}")
    
        new_vote = models.Vote(post_id = vote.post_id,user_id = current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "successfully added vote"}

    else:
        if not vote_found:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no such vote found")
        vote_query.delete(synchronize_session = False)
        db.commit()
        return {"message": "Successfully deleted vote!"}