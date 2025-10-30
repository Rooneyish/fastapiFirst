from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn

app = FastAPI()

@app.get("/blog")
def index(limit = 10, published: bool = True, sort: Optional[str] = None): # here we are setting default values and making sort optional
    # only fetch published blogs, limit to 10
    if published:
        return {'data': f'{limit} published Blogs from DB'}
    else:
        return {'data': f'{limit} all Blogs from DB'}

@app.get("/blog/unpublished")
def unpublished():
    # fetch unpublished blogs
    return {'data': 'unpublished blogs'}

@app.get("/blog/{id}")
def show(id: int):# <-- int type specified
    # fetch blog with id = id
    return {'data': id}


@app.get("/blog/{id}/comments")
def comments(id, limit = 10):
    # fetch comments of blog with id = id
    return {'data': {'1', '2'}}

# Creating a Blog model using Pydantic
class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None

# using the Blog model in a POST request
@app.post("/blog")
def create_blog(blog: Blog):
    return {'data': f'Blog titled {blog.title} created successfully!'}

# only for local testing/debugging
# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)