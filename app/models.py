from .database import Base
from sqlalchemy import Column, Integer,String,Boolean,ForeignKey
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship



# table model --> that's how our table is being created in postgres database
# post table model
class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer,primary_key=True,nullable=False)
    title = Column(String,nullable=False)
    content = Column(String,nullable = False)
    published = Column(Boolean,server_default = 'TRUE', nullable = False)
    created_at = Column(TIMESTAMP(timezone=True),nullable = False, server_default = text('now()'))
    owner_id = Column(Integer,ForeignKey("users.id",ondelete='CASCADE'),nullable=False)
    owner = relationship("User")
    

# Users table  model
class User(Base):
    __tablename__ = "users"   
    id = Column(Integer,primary_key=True,nullable=False)
    email = Column(String, nullable = False, unique = True)
    password = Column(String, nullable = False)
    created_at = Column(TIMESTAMP(timezone=True),nullable = False, server_default = text('now()'))
    
# votes table model
class Vote(Base):
    __tablename__ = "votes"
    post_id = Column(Integer,ForeignKey("posts.id",ondelete='CASCADE'),nullable = False,primary_key = True)
    user_id = Column(Integer,ForeignKey("users.id",ondelete='CASCADE'),nullable = True, primary_key = True)