from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class Post(BaseModel):
    title: str
    content: str
    author: str
    published: bool = False
    likes: int = 0


# fake database

fake_db = []
next_id = 1


@app.post("/posts")
def create_post(post: Post):
    global next_id
    post_dict = post.dict()
    post_dict["id"] = next_id
    fake_db.append(post_dict)
    next_id += 1
    return {"message": "Post created successfully", "post": post_dict}


@app.get("/posts/{post_id}")
def get_post(post_id: int):
    for post in fake_db:
        if post["id"] == post_id:
            return post
    return {"error": "post_id not found"}


@app.put("/posts/{post_id}")
def update_post(post_id: int, updated: Post):
    for i, post in enumerate(fake_db):
        if post["id"] == post_id:
            updated_dict = updated.dict()
            updated_dict["id"] = post_id
            fake_db[i] = updated_dict
            return {"message": "Post updated successfully", "post": updated_dict}
    return {"error": "Post not found"}


@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for i, post in enumerate(fake_db):
        if post["id"] == post_id:
            fake_db.pop(i)
            return {"message": f"Post {post_id} deleted"}
    return {"error": "Post not found"}
