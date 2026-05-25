from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


# USERS TABLE
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

    # ONE USER -> MANY POSTS
    posts = relationship("Post", back_populates="owner")


# POSTS TABLE
class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))

    # MANY POSTS -> ONE USER
    owner = relationship("User", back_populates="posts")