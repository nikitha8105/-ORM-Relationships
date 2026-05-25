from fastapi import FastAPI
from database import engine, SessionLocal
from models import Base, User, Post

# CREATE TABLES
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CREATE DATABASE SESSION
db = SessionLocal()


@app.get("/")
def home():
    return {"message": "ORM Relationship Project Running"}


# CREATE USER
@app.post("/create-user")
def create_user():

    new_user = User(name="Nikitha")

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created",
        "user_id": new_user.id
    }


# CREATE POSTS FOR USER
@app.post("/create-posts")
def create_posts():

    # GET USER
    user = db.query(User).filter(User.id == 1).first()

    # CREATE POSTS
    post1 = Post(title="Learning FastAPI", owner=user)
    post2 = Post(title="Learning SQLAlchemy", owner=user)

    db.add(post1)
    db.add(post2)

    db.commit()

    return {"message": "Posts created"}


# GET USER WITH POSTS
@app.get("/user-posts")
def get_user_posts():

    user = db.query(User).filter(User.id == 1).first()

    post_titles = []

    for post in user.posts:
        post_titles.append(post.title)

    return {
        "user": user.name,
        "posts": post_titles
    }


# GET POST OWNER
@app.get("/post-owner")
def get_post_owner():

    post = db.query(Post).filter(Post.id == 1).first()

    return {
        "post": post.title,
        "owner": post.owner.name
    }