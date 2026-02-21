from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="FastAPI Blog")

# ------------------------
# Models
# ------------------------
class Post(BaseModel):
    id: int
    title: str
    content: str
    published: bool = True

class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True

# ------------------------
# In-memory database
# ------------------------
posts_db: List[dict] = []
next_id = 1

# ------------------------
# Routes
# ------------------------

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI Blog 🚀"}

@app.get("/posts", response_model=List[Post])
def get_posts():
    return posts_db

@app.get("/posts/{post_id}", response_model=Post)
def get_post(post_id: int):
    for post in posts_db:
        if post["id"] == post_id:
            return post
    raise HTTPException(status_code=404, detail="Post not found")

@app.post("/posts", response_model=Post, status_code=201)
def create_post(post: PostCreate):
    global next_id
    new_post = post.model_dump()
    new_post["id"] = next_id
    posts_db.append(new_post)
    next_id += 1
    return new_post

@app.put("/posts/{post_id}", response_model=Post)
def update_post(post_id: int, updated_post: PostCreate):
    for post in posts_db:
        if post["id"] == post_id:
            post.update(updated_post.model_dump())
            return post
    raise HTTPException(status_code=404, detail="Post not found")

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    for index, post in enumerate(posts_db):
        if post["id"] == post_id:
            posts_db.pop(index)
            return
    raise HTTPException(status_code=404, detail="Post not found")