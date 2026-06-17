from fastapi import FastAPI
from typing import Optional

app = FastAPI()

fake_posts = [
    {"id": 1, "title": "Learn FastAPI", "author": "alice"},
    {"id": 2, "title": "Python Tips", "author": "bob"},
    {"id": 3, "title": "Async Python", "author": "alice"},
    {"id": 4, "title": "Pydantic Guide", "author": "carol"},
    {"id": 5, "title": "Docker Basics", "author": "bob"},
]


# GET/posts/{post_id}- path param to find one specific post
@app.get("/posts/{post_id}")
def get_post(post_id: int):
    for post in fake_posts:
        if post["id"] == post_id:
            return post

    return {"error": f"Post {post_id} not found"}


# GET /posts?skip=0&limit=5 — query params for pagination
@app.get("/posts")
def get_posts(skip: int = 0, limit: int = 5, author: Optional[str] = None):
    results = fake_posts

    if author:
        results = [p for p in results if results if p["author"] == author]

    return results[skip: skip+limit]


# GET /users/{user_id}/posts — path param for user identity
@app.get("/users/{user_id}/posts")
def get_user_posts(user_id: int):
    user_map = {1: "alice", 2: "bob", 3: "carol"}
    author = user_map.get(user_id)

    if not author:
        return {"error": f"User {user_id} not found"}

    user_posts = [p for p in fake_posts if p["author"] == author]
    return {"user_id": user_id, "author": author, "posts": user_posts}
