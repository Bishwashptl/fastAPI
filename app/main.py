from fastapi import FastAPI
from . import models
from .database import engine
from .router import post,user,auth,vote
from .env_config import settings
from fastapi.middleware.cors import CORSMiddleware

# models.Base.metadata.create_all(bind=engine)   

app = FastAPI()

origins = ['*']
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connecting to the database using psycopg2 library
'''
<-- SQL Method for contacting to the database -->
while True:                                                       # keep trying connecting with the database until it gets connected
    try:
            connection = psycopg2.connect(host = 'localhost',
                                      database = 'fastAPI',
                                      user = 'postgres',
                                      password = 'P3$122t5%',
                                      cursor_factory = RealDictCursor)
            cursor = connection.cursor() # the connect our app from the database
            print("Database connection was succesfull!")
            break
    except Exception as error:
        print("Database connection was failed!")
        print("Error",error)  
        time.sleep(2)      
'''          

# first get request for handeling at root
@app.get("/")
def root():
    Welcome_text = "Hello User, Welcome to our post api. Here you can create posts, see posts , update post and delete post"
    return Welcome_text


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)






